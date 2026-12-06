import { AlertCircle } from 'lucide-react'
import { useId, type InputHTMLAttributes } from 'react'
import { cn } from '../../lib/cn'

type Props = InputHTMLAttributes<HTMLInputElement> & { label: string; help?: string; error?: string }

export function Field({ label, help, error, className, id, ...rest }: Props) {
  const auto = useId()
  const fid = id ?? auto
  const helpId = `${fid}-help`
  const errId = `${fid}-err`
  const described = [help && helpId, error && errId].filter(Boolean).join(' ') || undefined
  return (
    <div className="grid gap-1.5">
      <label htmlFor={fid} className="font-heading font-bold text-text">{label}</label>
      {help && <p id={helpId} className="text-sm text-muted m-0">{help}</p>}
      <input
        id={fid}
        aria-invalid={error ? true : undefined}
        aria-describedby={described}
        className={cn('min-h-11 rounded-control border-2 bg-surface px-3 text-text', error ? 'border-danger' : 'border-border', className)}
        {...rest}
      />
      {error && (
        <p id={errId} className="m-0 flex items-start gap-1.5 text-sm font-bold text-danger">
          <AlertCircle aria-hidden className="mt-0.5 size-4 shrink-0" />
          <span>{error}</span>
        </p>
      )}
    </div>
  )
}
