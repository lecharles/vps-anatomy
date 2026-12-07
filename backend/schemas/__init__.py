from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List, Any

class MachineState(BaseModel):
    id: int
    timestamp: datetime
    hostname: str
    os: str
    arch: str
    cpus: int
    ram_gb: float
    disk_total_gb: float
    disk_used_gb: float
    uptime_days: int
    ip_public: str
    
    class Config:
        from_attributes = True

class ServiceState(BaseModel):
    id: int
    timestamp: datetime
    port: int
    bind: str
    name: str
    owner: str
    protocol: str
    public: bool
    status: str
    # S13b: a config path proven to exist on this disk at read time,
    # or None — the row is then served as unattributed, never guessed.
    config: Optional[str] = None
    
    class Config:
        from_attributes = True


class LatencyReading(BaseModel):
    """S14a — one loopback hop timing from the newest scan."""
    timestamp: datetime
    port: int
    connect_ms: Optional[float] = None
    ok: bool
    probes: int
    hits: int
    
    class Config:
        from_attributes = True


class LatencyDaily(BaseModel):
    """S34 — one UTC day of hop timings, folded to a single number.

    median_ms is the median of the day's per-scan probe medians;
    None means the day measured ports but nothing answered — the
    same stated gap as a raw row, never a zero that reads 'instant'.
    """
    day: str  # "YYYY-MM-DD", UTC — the same clock the trend buckets use
    median_ms: Optional[float] = None
    scans: int   # distinct probe blocks in the day
    ports: int   # distinct ports probed
    samples: int  # probe-block rows
    answered: int  # rows that actually answered on loopback

class ModuleState(BaseModel):
    id: int
    timestamp: datetime
    module_id: str
    name: str
    status: str
    data: Optional[dict] = None
    
    class Config:
        from_attributes = True

class ModuleHour(BaseModel):
    """S24 — one UTC hour of ONE resident's liveness record.

    `live / scans` is the share of that hour's probes that found the
    resident live. An hour with no probes is absent from the series —
    never a zero (same contract as /api/trends).
    """
    hour: str
    scans: int
    live: int


class HourlyTrend(BaseModel):
    hour: str
    scans: int
    # null = metric not requested via the `metrics` param; absent hour =
    # the scanner recorded nothing then.
    services_listening: Optional[int] = None
    modules_live: Optional[int] = None
    ram_gb_avg: Optional[float] = None
    disk_used_gb_avg: Optional[float] = None

    class Config:
        from_attributes = True

class Change(BaseModel):
    id: int
    timestamp: datetime
    change_type: str
    entity_type: str
    entity_id: str
    description: str
    old_value: Optional[Any] = None
    new_value: Optional[Any] = None
    
    class Config:
        from_attributes = True
