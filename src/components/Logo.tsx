import { Link } from 'react-router-dom'
import { useI18n } from '../i18n/i18n'

/** Self-made mark: a sun rising over a wave, inside a rounded square. */
export function LogoMark({ className = 'size-9' }: { className?: string }) {
  return (
    <svg viewBox="0 0 64 64" className={className} aria-hidden>
      <rect width="64" height="64" rx="14" fill="var(--surface)" stroke="var(--border)" strokeWidth="2" />
      <circle cx="32" cy="29" r="13" fill="var(--accent)" />
      <path d="M6 43q13-9 26 0t26 0v15H6z" fill="var(--primary)" />
      <path d="M6 51q13-8 26 0t26 0" fill="none" stroke="var(--surface)" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  )
}

export function Logo() {
  const { t } = useI18n()
  return (
    <Link to="/" className="inline-flex min-h-11 items-center gap-2.5 font-heading text-lg font-extrabold text-text no-underline">
      <LogoMark />
      <span>{t.brand}</span>
    </Link>
  )
}
