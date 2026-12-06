import { Link, NavLink, Outlet } from 'react-router-dom'
import { SITE } from '../config/site'
import { useI18n } from '../i18n/i18n'
import { Logo } from './Logo'
import { ThemeButton } from './ThemeButton'

export function Layout() {
  const { t, lang, setLang } = useI18n()
  const link = ({ isActive }: { isActive: boolean }) => `inline-flex min-h-11 items-center px-2 font-heading font-bold text-text ${isActive ? 'underline decoration-2 underline-offset-8' : 'no-underline hover:underline'}`
  return (
    <>
      <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:start-3 focus:top-3 focus:z-50 focus:rounded-control focus:bg-button focus:px-4 focus:py-3 focus:text-button-text">{t.skip}</a>
      <header className="sticky top-0 z-10 border-b-2 border-border bg-bg/95 backdrop-blur-sm">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center gap-x-4 gap-y-1 px-4 py-2">
          <Logo />
          <nav aria-label="Main" className="ms-auto flex flex-wrap items-center gap-1">
            <NavLink to="/" end className={link}>{t.nav.home}</NavLink>
            <NavLink to="/design-system" className={link}>{t.nav.designSystem}</NavLink>
          </nav>
          <div className="flex items-center gap-2">
            {SITE.arabicEnabled && (
              <button type="button" onClick={() => setLang(lang === 'en' ? 'ar' : 'en')} className="min-h-11 min-w-11 cursor-pointer rounded-full border-2 border-border bg-surface px-3.5 font-heading font-bold text-text" lang={lang === 'en' ? 'ar' : 'en'}>
                {t.lang.switch}
              </button>
            )}
            <ThemeButton />
          </div>
        </div>
      </header>
      <main id="main" tabIndex={-1} className="mx-auto max-w-6xl px-4 py-10 outline-none"><Outlet /></main>
      <footer className="border-t-2 border-border">
        <p className="mx-auto max-w-6xl px-4 py-6 text-sm text-muted">{t.demo} <Link to="/design-system">{t.nav.designSystem}</Link></p>
      </footer>
    </>
  )
}
