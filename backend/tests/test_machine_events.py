"""S35 — machine-event tests for detect_changes().

Reboots cannot be photographed, only inferred: if current uptime is
smaller than the wall gap since the previous machine row, a boot
happened in between. These tests pin the inference, its silences, and
the contract that the machine's baseline is machine history — not the
service/module baseline.
"""
from datetime import datetime, timedelta

from models import Change, MachineState, ServiceState, ModuleState
from core import detect_changes


def machine_scan(db, ts, uptime_days, uptime_seconds=None):
    """Write what a completed scan would have stored at time ts."""
    db.add(MachineState(timestamp=ts, hostname="testhost", os="TestOS",
                        arch="x86_64", cpus=4, ram_gb=7.7,
                        disk_total_gb=40.0, disk_used_gb=21.3,
                        uptime_days=uptime_days, ip_public="unknown"))
    db.commit()
    return uptime_seconds


def machine_events(db):
    return [
        (c.change_type, c.entity_type, c.entity_id)
        for c in db.query(Change).order_by(Change.id).all()
        if c.entity_type == "machine"
    ]


def test_uptime_below_the_gap_reads_as_a_reboot(db):
    # Last machine row is an hour old; uptime now reads 41 seconds.
    # No continuous clock does that — a boot happened in between.
    ts = datetime.utcnow() - timedelta(seconds=3600)
    machine_scan(db, ts, uptime_days=51)
    detect_changes(db, {"uptime_seconds": 41.3}, [], [])
    assert machine_events(db) == [("machine_rebooted", "machine", "machine")]


def test_reboot_row_states_its_evidence(db):
    ts = datetime.utcnow() - timedelta(seconds=3600)
    machine_scan(db, ts, uptime_days=51)
    detect_changes(db, {"uptime_seconds": 41.3}, [], [])
    row = db.query(Change).filter(Change.entity_type == "machine").one()
    assert "rebooted" in row.description
    assert row.old_value["uptime_days"] == 51
    assert row.old_value["scan_age_seconds"] >= 3590
    assert row.new_value["uptime_seconds"] == 41.3


def test_uptime_ticking_forward_records_nothing(db):
    # Normal successive scans: uptime grows by at least the scan gap.
    ts = datetime.utcnow() - timedelta(seconds=30)
    machine_scan(db, ts, uptime_days=51)
    detect_changes(db, {"uptime_seconds": 51 * 86400 + 60}, [], [])
    assert machine_events(db) == []


def test_reboot_fires_once_then_goes_quiet(db):
    # Scan A: boot happened between scans — one event.
    ts = datetime.utcnow() - timedelta(seconds=3600)
    machine_scan(db, ts, uptime_days=51)
    detect_changes(db, {"uptime_seconds": 41.3}, [], [])
    assert len(machine_events(db)) == 1
    # Scan B (30s later, uptime 71s): the gap is 30s, uptime clears it.
    # The reboot is a stated fact, not a story retold every scan.
    machine_scan(db, datetime.utcnow(), uptime_days=0)
    detect_changes(db, {"uptime_seconds": 71.3}, [], [])
    assert len(machine_events(db)) == 1


def test_no_machine_history_is_a_silent_baseline(db):
    # First-ever machine row: nothing to diff against, so nothing moved.
    detect_changes(db, {"uptime_seconds": 12.5}, [], [])
    assert machine_events(db) == []


def test_unreadable_uptime_is_a_gap_not_a_reboot(db):
    # /proc/uptime unreadable (None) must never claim a reset; a fake
    # zero here would fabricate the very event this diff reports.
    ts = datetime.utcnow() - timedelta(seconds=3600)
    machine_scan(db, ts, uptime_days=51)
    detect_changes(db, {"uptime_seconds": None}, [], [])
    assert machine_events(db) == []


def test_empty_machine_dict_stays_quiet(db):
    ts = datetime.utcnow() - timedelta(seconds=3600)
    machine_scan(db, ts, uptime_days=51)
    detect_changes(db, {}, [], [])
    assert machine_events(db) == []


def test_reboot_on_a_listenerless_host_is_still_an_event(db):
    # The service/module baseline mutes seed noise on the very first
    # scan; the MACHINE baseline is machine history. A host with zero
    # listeners and a week of machine rows rebooted for real — and the
    # feed says so. (This is why the block does not reuse `baseline`.)
    ts = datetime.utcnow() - timedelta(seconds=3600)
    machine_scan(db, ts, uptime_days=7)
    db.add(ServiceState(timestamp=ts, port=9, bind="127.0.0.1",
                        name="discard", owner="pid", protocol="tcp",
                        public=False, status="running"))
    db.commit()
    detect_changes(db, {"uptime_seconds": 12.0}, [], [])
    assert machine_events(db) == [("machine_rebooted", "machine", "machine")]
