import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react'
import { ar, en, type Dict } from './dict'

export type Lang = 'en' | 'ar'
const KEY = 'acv-lang'
const dicts: Record<Lang, Dict> = { en, ar }

function readLang(): Lang {
  try { if (localStorage.getItem(KEY) === 'ar') return 'ar' } catch { /* blocked */ }
  return 'en'
}

type Ctx = { lang: Lang; dir: 'ltr' | 'rtl'; t: Dict; setLang: (l: Lang) => void }
const I18nCtx = createContext<Ctx | null>(null)

export function LanguageProvider({ children }: { children: ReactNode }) {
  const [lang, set] = useState<Lang>(() => readLang())
  const dir = lang === 'ar' ? 'rtl' : 'ltr'
  useEffect(() => {
    document.documentElement.setAttribute('lang', lang)
    document.documentElement.setAttribute('dir', dir)
  }, [lang, dir])
  const setLang = useCallback((l: Lang) => {
    set(l)
    try { localStorage.setItem(KEY, l) } catch { /* blocked */ }
  }, [])
  const value = useMemo(() => ({ lang, dir, t: dicts[lang], setLang }) as Ctx, [lang, dir, setLang])
  return <I18nCtx.Provider value={value}>{children}</I18nCtx.Provider>
}

export function useI18n() {
  const c = useContext(I18nCtx)
  if (!c) throw new Error('useI18n must be used inside LanguageProvider')
  return c
}
