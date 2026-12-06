import { Link } from 'react-router-dom'
import { useI18n } from '../i18n/i18n'
import { Button } from '../components/ui/Button'

export function Home() {
  const { t } = useI18n()
  return (
    <section className="grid justify-items-start gap-4">
      <h1 className="m-0 text-[clamp(2.25rem,5vw,3.5rem)]">{t.home.title}</h1>
      <p className="m-0 text-muted">{t.home.body}</p>
      <Link to="/design-system" className="no-underline"><Button size="lg" tabIndex={-1}>{t.nav.designSystem}</Button></Link>
    </section>
  )
}

export function NotFound() {
  const { t } = useI18n()
  return (
    <section className="grid justify-items-start gap-4">
      <h1 className="m-0 text-4xl">{t.notFound.title}</h1>
      <p className="m-0 text-muted">{t.notFound.body}</p>
      <Link to="/" className="no-underline"><Button tabIndex={-1}>{t.notFound.home}</Button></Link>
    </section>
  )
}
