import { Check, ChevronDown, Contrast, Moon, Sun } from 'lucide-react'
import { useEffect, useId, useRef, useState } from 'react'
import { useI18n } from '../i18n/i18n'
import { THEME_NAMES, useTheme, type ThemeName } from '../lib/theme'

const icons = { light: Sun, dark: Moon, contrast: Contrast } as const

export function ThemeButton() {
  const { theme, setTheme } = useTheme()
  const { t } = useI18n()
  const [open, setOpen] = useState(false)
  const [msg, setMsg] = useState('')
  const wrap = useRef<HTMLDivElement>(null)
  const btn = useRef<HTMLButtonElement>(null)
  const menuId = useId()
  const Icon = icons[theme]
  const label = (n: ThemeName) => t.theme[n]

  useEffect(() => {
    if (!open) return
    const first = wrap.current?.querySelector<HTMLElement>('[role="menuitemradio"][aria-checked="true"]')
    first?.focus()
    const onDoc = (e: MouseEvent) => { if (!wrap.current?.contains(e.target as Node)) setOpen(false) }
    document.addEventListener('mousedown', onDoc)
    return () => document.removeEventListener('mousedown', onDoc)
  }, [open])

  const choose = (n: ThemeName) => {
    setTheme(n)
    setMsg(t.theme.announce.replace('{name}', label(n)))
    setOpen(false)
    btn.current?.focus()
  }
  const onKey = (e: React.KeyboardEvent) => {
    const items = Array.from(wrap.current?.querySelectorAll<HTMLElement>('[role="menuitemradio"]') ?? [])
    const i = items.indexOf(document.activeElement as HTMLElement)
    if (e.key === 'Escape') { setOpen(false); btn.current?.focus() }
    else if (e.key === 'ArrowDown') { e.preventDefault(); items[(i + 1) % items.length]?.focus() }
    else if (e.key === 'ArrowUp') { e.preventDefault(); items[(i - 1 + items.length) % items.length]?.focus() }
    else if (e.key === 'Tab') setOpen(false)
  }

  return (
    <div className="relative" ref={wrap} onKeyDown={onKey}>
      <button
        ref={btn}
        type="button"
        aria-expanded={open}
        aria-haspopup="menu"
        aria-controls={open ? menuId : undefined}
        onClick={() => setOpen((o) => !o)}
        className="inline-flex min-h-11 min-w-11 cursor-pointer items-center gap-2 rounded-full border-2 border-border bg-surface px-3.5 font-heading font-bold text-text"
      >
        <Icon aria-hidden className="size-5" />
        <span>{t.theme.button}</span>
        <ChevronDown aria-hidden className="size-4" />
      </button>
      {open && (
        <div id={menuId} role="menu" aria-label={t.theme.menu} className="absolute end-0 z-20 mt-2 grid min-w-52 gap-1 rounded-panel border-2 border-border bg-surface p-2 shadow-[0_10px_30px_-8px_rgba(0,0,0,0.25)]">
          {THEME_NAMES.map((n) => {
            const I = icons[n]
            return (
              <button key={n} type="button" role="menuitemradio" aria-checked={theme === n} onClick={() => choose(n)}
                className="flex min-h-11 w-full cursor-pointer items-center gap-2.5 rounded-control bg-transparent px-3 text-start font-heading font-bold text-text hover:bg-bg">
                <I aria-hidden className="size-5" />
                <span className="flex-1">{label(n)}</span>
                {theme === n && <Check aria-hidden className="size-5" />}
              </button>
            )
          })}
        </div>
      )}
      <span role="status" aria-live="polite" className="sr-only">{msg}</span>
    </div>
  )
}
