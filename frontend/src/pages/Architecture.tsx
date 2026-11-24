import { useState } from 'react'
import { useApi } from '../hooks/useApi'
import TrendBars, { rollupDaily, type TrendPoint } from '../components/TrendBars'
import PeriodToggle, { PERIOD_HOURS, type Period } from '../components/PeriodToggle'

type Service = { port: number; name: string }
type Module = { module_id: string; status: string }
type TrendRow = { hour: string; modules_live: number | null }

type NodeDef = { name: string; sub?: string; live?: boolean | null; accent: string }

const ACCENTS: Record<string, string> = {
  x: 'var(--purple)',
  s: 'var(--success)',
  w: 'var(--warning)',
  i: 'var(--info)',
  p: 'var(--coral)',
  n: 'var(--primary)',
}

// layout (viewBox units)
const VBW = 1000
const BAND_X = 20
const BAND_W = VBW - 40
const BAND_PAD_X = 16
const NODE_H = 58
const NODE_GAP = 12
const LABEL_H = 26
const BAND_H = LABEL_H + NODE_H + 16
const GAP = 24
const Y0 = 6

function Tier({ y, label, right, nodes }: { y: number; label: string; right?: string; nodes: NodeDef[] }) {
  const n = Math.max(nodes.length, 1)
  const nodeW = (BAND_W - 2 * BAND_PAD_X - (n - 1) * NODE_GAP) / n
  const ny = y + LABEL_H
  return (
    <g>
      <rect x={BAND_X} y={y} width={BAND_W} height={BAND_H} rx={10} style={{ fill: 'none', stroke: 'var(--hairline-2)', strokeOpacity: 0.55 }} />
      <text x={BAND_X + 14} y={y + 16} style={{ fontSize: 10, fontWeight: 600, letterSpacing: '1.4px', fill: 'var(--text-faint)', fontFamily: 'var(--font-mono)' }}>{label.toUpperCase()}</text>
      {right && (
        <text x={BAND_X + BAND_W - 14} y={y + 16} textAnchor="end" style={{ fontSize: 10, fill: 'var(--text-faint)', fontFamily: 'var(--font-mono)' }}>{right}</text>
      )}
      {nodes.map((node, i) => {
        const nx = BAND_X + BAND_PAD_X + i * (nodeW + NODE_GAP)
        const stroke = ACCENTS[node.accent] ?? 'var(--hairline-2)'
        const cy = ny + NODE_H / 2
        return (
          <g key={node.name + i}>
            <rect x={nx} y={ny} width={nodeW} height={NODE_H} rx={8}
              style={{ fill: 'var(--surface-elevated)', stroke, strokeOpacity: 0.6, strokeWidth: 1.2 }} />
            {node.live !== undefined && node.live !== null && (
              <circle cx={nx + 11} cy={cy} r={3.5} style={{ fill: node.live ? 'var(--success)' : 'var(--danger)' }} />
            )}
            <text x={nx + nodeW / 2} y={node.sub ? cy - 2 : cy + 4} textAnchor="middle"
              style={{ fontSize: 12, fontWeight: 600, fill: 'var(--text-bright)' }}>{node.name}</text>
            {node.sub && (
              <text x={nx + nodeW / 2} y={cy + 14} textAnchor="middle"
                style={{ fontSize: 9.5, fill: 'var(--text-muted)' }}>{node.sub}</text>
            )}
          </g>
        )
      })}
    </g>
  )
}

function Connector({ y }: { y: number }) {
  return (
    <line x1={VBW / 2} y1={y} x2={VBW / 2} y2={y + GAP - 9}
      style={{ stroke: 'var(--text-faint)', strokeWidth: 1.2, strokeOpacity: 0.6 }}
      markerEnd="url(#arch-arr)" />
  )
}

export default function Architecture() {
  const { data: services } = useApi<Service[]>('/api/services/')
  const { data: modules } = useApi<Module[]>('/api/modules/')
  const [period, setPeriod] = useState<Period>('day')
  const { data: modTrend } = useApi<TrendRow[]>(
    `/api/trends/?hours=${PERIOD_HOURS[period]}&metrics=modules`,
    60000,
  )
  const modHourly = (modTrend ?? []).map((t): TrendPoint => ({ hour: t.hour, value: t.modules_live }))
  const modPoints = period === 'day' ? modHourly : rollupDaily(modHourly)
  const ports = new Set((services ?? []).map((s) => s.port))
  // S23 — a node is only 'measured' when the scan data behind it has
  // actually arrived. While a poll is pending its live prop is
  // undefined: no dot, no count, no claim. mod() answers only once
  // /api/modules/ has answered; ports.has() only once /api/services/ has.
  const mod = (id: string) => (modules === null ? undefined :
    (modules ?? []).find((mm) => mm.module_id === id)?.status === 'live')

  // Per-tier honest counter: of the nodes this tier can measure, how
  // many are live right now. A tier that measures nothing (Storage)
  // says nothing.
  const measure = (nodes: NodeDef[], loaded: boolean) => {
    if (!loaded) return 'scanning…'
    const meas = nodes.filter((n) => n.live !== undefined)
    if (meas.length === 0) return undefined
    return `${meas.filter((n) => n.live).length} of ${meas.length} measured live`
  }

  const apps: NodeDef[] = (services ?? [])
    .filter((s) => s.port >= 3000 && s.port <= 9999 && ![3306, 5432, 6379, 9090, 9200].includes(s.port))
    .sort((a, b) => a.port - b.port)
    .slice(0, 6)
    .map((s) => ({ name: s.name, sub: `:${s.port}`, accent: 'i', live: ports.has(s.port) }))
  // S23: the pending/empty placeholders carry live=undefined — before
  // this slice 'scanning…' wore a red dot, a fake claim on a diagram
  // that promises dots only for measurements.
  if (apps.length === 0) apps.push({ name: services ? 'none in range' : 'scanning…', accent: 'i' })

  const access: NodeDef[] = [
    { name: 'Telegram', sub: 'Bot API · users', accent: 'x' },
    { name: 'Browser', sub: 'you, right now', accent: 'x' },
    { name: 'SSH :22', sub: 'operator', accent: 'x', live: services ? ports.has(22) : undefined },
    { name: 'Model APIs', sub: 'remote inference', accent: 'x' },
  ]
  const agents: NodeDef[] = [
    { name: 'Hermes', sub: 'gateway · memory · skills', accent: 's', live: mod('hermes') },
    { name: 'OpenClaw', sub: 'assistant runtime', accent: 's', live: mod('openclaw') },
    { name: 'OpenCode', sub: 'shared coding engine', accent: 's', live: mod('opencode') },
    { name: 'Pi', sub: 'minimal lane', accent: 's' },
  ]
  const runtime: NodeDef[] = [
    { name: 'systemd', sub: 'services + user units', accent: 'w' },
    { name: 'Docker', sub: 'containers', accent: 'w', live: mod('docker') },
    { name: 'Cron', sub: 'schedules', accent: 'w', live: mod('cron') },
    { name: 'Ollama', sub: ':11434 local models', accent: 'w', live: mod('ollama') },
  ]

  const tiers: { label: string; right?: string; nodes: NodeDef[] }[] = [
    { label: 'Access — outside world', nodes: access, right: measure(access, services !== null) },
    { label: 'Agents', nodes: agents, right: measure(agents, modules !== null) },
    { label: 'Runtime — keeps everything alive', nodes: runtime, right: measure(runtime, modules !== null) },
    {
      label: 'Apps — HTTP surfaces',
      right: services ? `${services.length} listeners live · ${apps.length} shown` : 'scanning…',
      nodes: apps,
    },
    {
      label: 'Storage — what persists',
      nodes: [
        { name: 'Git repos', sub: 'code + history', accent: 'p' },
        { name: 'sqlite', sub: 'sessions · scanner', accent: 'p' },
        { name: 'Postgres · Redis', sub: 'via Docker', accent: 'p' },
        { name: 'Markdown', sub: 'memory · skills', accent: 'p' },
        { name: 'Secrets', sub: 'env · 700 perms', accent: 'p' },
      ],
    },
  ]

  const H = Y0 + tiers.length * BAND_H + (tiers.length - 1) * GAP + 6

  return (
    <div>
      <div className="page-head">
        <h1>Architecture</h1>
        <p className="sub">Five tiers, top to bottom. Dots and per-tier counts show what the scanner measured
          live at the last scan — a tier states a number only for what it can actually measure, and the
          Storage tier measures nothing.</p>
      </div>

      <div className="diagram" style={{ marginTop: 18 }}>
        <svg className="diagram-svg" style={{ '--tw': `${VBW}px` } as React.CSSProperties} viewBox={`0 0 ${VBW} ${H}`} role="img" aria-label="Architecture tiers diagram">
          <defs>
            <marker id="arch-arr" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">
              <path d="M0,0 L7,3 L0,6" style={{ fill: 'none', stroke: 'var(--text-faint)', strokeWidth: 1.2 }} />
            </marker>
          </defs>
          {tiers.map((t, i) => {
            const y = Y0 + i * (BAND_H + GAP)
            return (
              <g key={t.label}>
                {i > 0 && <Connector y={y - GAP} />}
                <Tier y={y} label={t.label} right={t.right} nodes={t.nodes} />
              </g>
            )
          })}
        </svg>
      </div>

      <section style={{ marginTop: 30 }}>
        <div className="sec-head">
          <div>
            <h2 className="sec">
              {period === 'day' ? 'Live residents, hour by hour' : 'Live residents, day by day'}
            </h2>
            <p className="sec-sub">
              {period === 'day' ? (
                <>How many modules the scanner found <em>live</em> in each UTC hour —
                  rolled up from <code>/api/trends</code> with <code>metrics=modules</code>.
                  A dip is a real event: something stopped living in that window and
                  the change log records which.</>
              ) : (
                <>How many modules the scanner found <em>live</em>, one bar per UTC day
                  over the last {period === 'week' ? 'seven' : 'thirty'} — each day the mean
                  of its hourly rollups from <code>/api/trends</code>. A dip is a real
                  event: something stopped living in that window and the change log
                  records which.</>
              )}
            </p>
          </div>
          <PeriodToggle value={period} onChange={setPeriod} />
        </div>
        <div className="diagram">
          <TrendBars
            points={modPoints}
            tickStyle={period === 'day' ? 'hour' : 'date'}
            label={period === 'day'
              ? 'Live resident modules per hour, last 24 hours'
              : `Live resident modules per day, last ${period === 'week' ? 7 : 30} days`}
            emptyText={period === 'day'
              ? 'No recorded hours yet — history builds as the scanner runs.'
              : 'No recorded days yet — history builds as the scanner runs.'}
            accent="var(--success)"
            seriesName="Live residents"
            unit="kernel modules found loaded"
            perBar={period === 'day' ? 'one bar = one UTC hour' : 'one bar = one UTC day, mean of its hours'}
          />
        </div>
      </section>

      <div className="seealso">
        See also: <a href="/signal-flow">Signal Flow</a> · <a href="/data-flow">Data Flow</a> · <a href="/modules">Modules</a>
      </div>
    </div>
  )
}
