import { createContext, useCallback, useContext, useMemo, useState, type ReactNode } from 'react'
import tokens from '../styles/tokens.json'

export type ThemeName = keyof typeof tokens.themes
export const THEME_NAMES = Object.keys(tokens.themes) as ThemeName[]
const KEY = 'acv-theme'

export function readStoredTheme(): ThemeName {
  try {
    const s = localStorage.getItem(KEY)
    if (s && s in tokens.themes) return s as ThemeName
  } catch { /* storage blocked: fall back to light */ }
  return 'light'
}

export function applyTheme(name: ThemeName, animate = false) {
  const root = document.documentElement
  if (animate) {
    root.classList.add('theme-anim')
    window.setTimeout(() => root.classList.remove('theme-anim'), 260)
  }
  root.setAttribute('data-theme', name)
  root.style.colorScheme = tokens.themes[name].colorScheme
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', tokens.metaThemeColor[name])
}

type Ctx = { theme: ThemeName; setTheme: (t: ThemeName) => void }
const ThemeCtx = createContext<Ctx | null>(null)

export function ThemeProvider({ children }: { children: ReactNode }) {
  const [theme, set] = useState<ThemeName>(() => readStoredTheme())
  const setTheme = useCallback((t: ThemeName) => {
    set(t)
    applyTheme(t, true)
    try { localStorage.setItem(KEY, t) } catch { /* storage blocked: choice lasts this visit only */ }
  }, [])
  const value = useMemo(() => ({ theme, setTheme }), [theme, setTheme])
  return <ThemeCtx.Provider value={value}>{children}</ThemeCtx.Provider>
}

export function useTheme() {
  const c = useContext(ThemeCtx)
  if (!c) throw new Error('useTheme must be used inside ThemeProvider')
  return c
}
