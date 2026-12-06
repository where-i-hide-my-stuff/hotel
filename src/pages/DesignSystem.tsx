import { useState, type ReactNode } from 'react'
import { Button } from '../components/ui/Button'
import { Field } from '../components/ui/Field'
import { Alert, Badge, EmptyState, Skeleton } from '../components/ui/Feedback'
import { SolsticeArc } from '../components/SolsticeArc'
import { LogoMark } from '../components/Logo'
import { useI18n } from '../i18n/i18n'
import { PAIRS, ratio } from '../lib/contrast'
import { THEME_NAMES, useTheme } from '../lib/theme'
import tokens from '../styles/tokens.json'

const TOKEN_KEYS = ['bg', 'surface', 'text', 'muted', 'primary', 'button', 'buttonText', 'accent', 'accentText', 'border', 'focus', 'danger', 'success'] as const

function Section({ id, title, children }: { id: string; title: string; children: ReactNode }) {
  return (
    <section aria-labelledby={id} className="grid gap-4 border-t-2 border-border pt-8">
      <h2 id={id} className="m-0 text-3xl">{title}</h2>
      {children}
    </section>
  )
}

function ThemePanel({ name }: { name: (typeof THEME_NAMES)[number] }) {
  const th = tokens.themes[name] as Record<string, string>
  return (
    <div data-theme={name} className="grid gap-3 rounded-panel border-2 border-border bg-bg p-4 text-text">
      <h3 className="m-0 text-xl">{th.label}</h3>
      <ul className="m-0 grid list-none grid-cols-2 gap-x-3 gap-y-1.5 p-0 text-sm">
        {TOKEN_KEYS.map((k) => (
          <li key={k} className="flex items-center gap-2">
            <i aria-hidden className="size-5 shrink-0 rounded-md border border-border" style={{ background: th[k] }} />
            <span>{k}</span><code className="ms-auto tnum">{th[k]}</code>
          </li>
        ))}
      </ul>
      <table className="w-full border-collapse text-sm">
        <caption className="sr-only">Contrast checks for {th.label}</caption>
        <thead><tr><th scope="col" className="py-1 text-start">Pair</th><th scope="col" className="py-1 text-start">Ratio</th><th scope="col" className="py-1 text-start">AA</th><th scope="col" className="py-1 text-start">Min</th></tr></thead>
        <tbody>
          {PAIRS.map((p) => {
            const r = ratio(th[p.fg], th[p.bg]); const ok = r >= p.min
            return <tr key={p.label} className="border-t border-border"><td className="py-1 pe-2">{p.label}</td><td className="tnum py-1 pe-2">{r.toFixed(2)}:1</td><td className="py-1 font-bold">{ok ? 'Pass' : 'Fail'}</td><td className="tnum py-1">{p.min}</td></tr>
          })}
        </tbody>
      </table>
    </div>
  )
}

export function DesignSystem() {
  const { t, lang, setLang } = useI18n()
  const { theme } = useTheme()
  const [step, setStep] = useState<0 | 1 | 2 | 3>(0)
  const [name, setName] = useState('')
  const [touched, setTouched] = useState(false)
  const [busy, setBusy] = useState(false)

  return (
    <div className="grid gap-10">
      <header className="grid gap-3">
        <h1 className="m-0 text-[clamp(2.25rem,5vw,3.5rem)]">Design system</h1>
        <p className="m-0 text-muted">Direction A, Sunlit Arc. Three themes, two directions. Current theme: <strong className="text-text">{tokens.themes[theme].label}</strong>. Use the Theme button in the header to switch. Hover, focus and pressed states are live on every control below.</p>
        <div className="flex flex-wrap items-center gap-3">
          <Button variant="secondary" onClick={() => setLang(lang === 'en' ? 'ar' : 'en')} aria-pressed={lang === 'ar'}>
            Direction: {lang === 'ar' ? 'RTL (Arabic preview)' : 'LTR (English)'}
          </Button>
          <span className="text-sm text-muted">Arabic text here is a layout preview only; it has not been proofread by a native editor.</span>
        </div>
      </header>

      <Section id="themes" title="Themes and tokens">
        <p className="m-0 text-muted">Three-layer tokens: primitive hex values in tokens.json, semantic names (bg, text, button) as CSS variables on data-theme, component classes use only semantic names. Contrast is computed from the same file and enforced by the test suite.</p>
        <div className="grid gap-4 lg:grid-cols-3">{THEME_NAMES.map((n) => <ThemePanel key={n} name={n} />)}</div>
      </Section>

      <Section id="type" title="Type">
        <div className="grid gap-3">
          <p className="m-0 font-heading text-[clamp(2.25rem,5vw,3.5rem)] font-extrabold leading-none">{t.sample.heading}</p>
          <p className="m-0 font-heading text-3xl font-bold">Heading 2, Cairo Variable</p>
          <p className="m-0 font-heading text-xl font-bold">Heading 3, Cairo Variable</p>
          <p className="m-0">{t.sample.body} Body text, Almarai, 17px, line height 1.6, line length at most 70 characters.</p>
          <p className="m-0 text-sm text-muted">Small muted text. Prices use tabular numerals: <span className="tnum font-bold text-text">1,234.50 / 9,876.00</span></p>
        </div>
      </Section>

      <Section id="buttons" title="Buttons">
        <div className="flex flex-wrap items-center gap-3">
          <Button>{t.sample.cta}</Button>
          <Button variant="secondary">Secondary</Button>
          <Button variant="accent">Accent</Button>
          <Button variant="ghost">Ghost</Button>
          <Button size="lg">Large</Button>
          <Button disabled>Disabled</Button>
          <Button loading>Loading</Button>
        </div>
      </Section>

      <Section id="forms" title="Form fields">
        <div className="grid max-w-md gap-4">
          <Field label={t.sample.nameLabel} help={t.sample.nameHelp} value={name} onChange={(e) => setName(e.target.value)} onBlur={() => setTouched(true)} error={touched && !name.trim() ? t.sample.nameError : undefined} autoComplete="name" />
          <Field label="Check-in date" type="date" />
          <Button loading={busy} onClick={() => { setBusy(true); window.setTimeout(() => setBusy(false), 1200) }}>Try loading state</Button>
        </div>
      </Section>

      <Section id="feedback" title="Feedback, empty and loading states">
        <div className="grid gap-3 md:grid-cols-2">
          <Alert kind="info">Prices on this site are DEMO CONTENT.</Alert>
          <Alert kind="success">Request prepared. Nothing has been sent yet.</Alert>
          <Alert kind="error">Choose a check-out date after check-in.</Alert>
          <div className="flex items-center gap-3"><Badge>DEMO CONTENT</Badge><span className="text-muted">Badge</span></div>
        </div>
        <EmptyState title={t.sample.emptyTitle} body={t.sample.emptyBody} action={<Button variant="secondary">Change dates</Button>} />
        <div className="grid gap-2" aria-label="Loading example"><Skeleton className="h-6 w-2/3" /><Skeleton className="h-24 w-full" /></div>
      </Section>

      <Section id="arc" title="Signature: the Solstice Arc">
        <p className="m-0 text-muted">The sun moves along a dashed path as the guest moves through the booking steps. Movement uses transform and opacity only, and is off under reduced motion (the sun jumps, nothing is lost).</p>
        <SolsticeArc step={step} />
        <div className="flex flex-wrap gap-3">
          <Button variant="secondary" onClick={() => setStep((s) => (Math.max(0, s - 1) as 0 | 1 | 2 | 3))} disabled={step === 0}>Back</Button>
          <Button onClick={() => setStep((s) => (Math.min(3, s + 1) as 0 | 1 | 2 | 3))} disabled={step === 3}>Next step</Button>
        </div>
      </Section>

      <Section id="logo" title="Logo">
        <div className="flex flex-wrap items-center gap-6"><LogoMark className="size-20" /><LogoMark className="size-9" /><LogoMark className="size-6" /></div>
        <p className="m-0 text-sm text-muted">Self-made mark: a sun rising over a wave. Uses theme tokens, so it follows every theme.</p>
      </Section>
    </div>
  )
}
