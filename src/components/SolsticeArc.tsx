import { useI18n } from '../i18n/i18n'

const CX = 200, CY = 128, RX = 170, RY = 108
const angles = [180, 120, 60, 0]
const pt = (deg: number) => ({ x: CX + RX * Math.cos((deg * Math.PI) / 180), y: CY - RY * Math.sin((deg * Math.PI) / 180) })
const seg = (a: number, b: number) => {
  const p = pt(a), q = pt(b)
  return `M${p.x.toFixed(1)},${p.y.toFixed(1)} A${RX},${RY} 0 0 1 ${q.x.toFixed(1)},${q.y.toFixed(1)}`
}

/** Signature element: the sun travels along a dashed path as the guest moves through the 4 booking steps. step is 0..3. */
export function SolsticeArc({ step }: { step: 0 | 1 | 2 | 3 }) {
  const { t, dir } = useI18n()
  const labels = [t.steps.dates, t.steps.room, t.steps.details, t.steps.review]
  const mirror = dir === 'rtl' ? 'scale(-1,1) translate(-400,0)' : undefined
  const sun = pt(angles[step])
  return (
    <figure className="m-0 w-full max-w-md" role="progressbar" aria-valuemin={1} aria-valuemax={4} aria-valuenow={step + 1} aria-valuetext={`${step + 1} / 4: ${labels[step]}`} aria-label="Booking progress">
      <svg viewBox="0 0 400 150" className="h-auto w-full" aria-hidden>
        <g transform={mirror}>
          {angles.slice(0, 3).map((a, i) => (
            <g key={a}>
              <path d={seg(a, angles[i + 1])} fill="none" stroke="var(--border)" strokeWidth="3" strokeDasharray="2 9" strokeLinecap="round" />
              <path className="arc-seg" d={seg(a, angles[i + 1])} fill="none" stroke="var(--primary)" strokeWidth="5" strokeLinecap="round" opacity={i < step ? 1 : 0} />
            </g>
          ))}
          {angles.map((a, i) => (
            <circle key={a} cx={pt(a).x} cy={pt(a).y} r="6" fill="var(--surface)" stroke="var(--primary)" strokeWidth="3" opacity={i <= step ? 0 : 1} />
          ))}
          <g className="arc-sun" style={{ transform: `translate(${sun.x}px, ${sun.y}px)` }}>
            <circle r="20" fill="var(--accent)" opacity="0.35" />
            <circle r="13" fill="var(--accent)" stroke="var(--accent-text)" strokeWidth="2" />
          </g>
        </g>
      </svg>
      <ol className="m-0 grid list-none grid-cols-4 gap-1 p-0 text-center text-sm">
        {labels.map((l, i) => (
          <li key={l} className={i === step ? 'font-bold text-text' : 'text-muted'} aria-current={i === step ? 'step' : undefined}>
            {i < step ? '✓ ' : ''}{l}
          </li>
        ))}
      </ol>
    </figure>
  )
}
