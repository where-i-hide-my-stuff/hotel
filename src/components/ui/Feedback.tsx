import { AlertCircle, CheckCircle2, Info } from 'lucide-react'
import type { ReactNode } from 'react'
import { cn } from '../../lib/cn'

const tone = {
  info: { icon: Info, cls: 'border-primary text-text', word: 'Note' },
  success: { icon: CheckCircle2, cls: 'border-success text-text', word: 'Done' },
  error: { icon: AlertCircle, cls: 'border-danger text-text', word: 'Problem' },
} as const

/** Status is never colour alone: each alert has an icon and a word. */
export function Alert({ kind = 'info', children, role }: { kind?: keyof typeof tone; children: ReactNode; role?: 'status' | 'alert' }) {
  const { icon: Icon, cls, word } = tone[kind]
  return (
    <div role={role ?? (kind === 'error' ? 'alert' : 'status')} className={cn('flex gap-3 rounded-control border-2 bg-surface p-3', cls)}>
      <Icon aria-hidden className="mt-0.5 size-5 shrink-0" />
      <p className="m-0"><strong>{word}: </strong>{children}</p>
    </div>
  )
}

export function Badge({ children }: { children: ReactNode }) {
  return <span className="inline-flex items-center rounded-full bg-accent px-3 py-0.5 text-sm font-bold text-accent-text">{children}</span>
}

export function Skeleton({ className }: { className?: string }) {
  return <div aria-hidden className={cn('skeleton rounded-control', className)} />
}

export function EmptyState({ title, body, action }: { title: string; body: string; action?: ReactNode }) {
  return (
    <div className="grid justify-items-start gap-2 rounded-panel border-2 border-dashed border-border bg-surface p-6">
      <h3 className="m-0 text-xl">{title}</h3>
      <p className="m-0 text-muted">{body}</p>
      {action}
    </div>
  )
}
