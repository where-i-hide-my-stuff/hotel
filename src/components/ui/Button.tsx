import { Loader2 } from 'lucide-react'
import type { ButtonHTMLAttributes } from 'react'
import { cn } from '../../lib/cn'

type Props = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary' | 'ghost' | 'accent'
  size?: 'md' | 'lg'
  loading?: boolean
}
const base = 'inline-flex items-center justify-center gap-2 rounded-control font-heading font-bold min-h-11 min-w-11 cursor-pointer select-none transition-[transform,opacity] duration-150 ease-out active:scale-[0.98] disabled:cursor-not-allowed disabled:opacity-60 disabled:active:scale-100'
const variants = {
  primary: 'bg-button text-button-text hover:opacity-90',
  secondary: 'bg-surface text-text border-2 border-border hover:border-text',
  ghost: 'bg-transparent text-text hover:bg-surface',
  accent: 'bg-accent text-accent-text hover:opacity-90',
}
const sizes = { md: 'px-4 text-base', lg: 'px-6 text-lg min-h-12' }

export function Button({ variant = 'primary', size = 'md', loading, disabled, className, children, type = 'button', ...rest }: Props) {
  return (
    <button type={type} className={cn(base, variants[variant], sizes[size], className)} disabled={disabled || loading} aria-busy={loading || undefined} {...rest}>
      {loading && <Loader2 aria-hidden className="size-5 animate-spin motion-reduce:animate-none" />}
      {children}
    </button>
  )
}
