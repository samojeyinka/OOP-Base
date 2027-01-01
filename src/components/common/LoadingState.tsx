import { Loader2 } from 'lucide-react'
import { cn } from '../../lib/cn'

export interface LoadingStateProps {
  label?: string
  className?: string
  fullHeight?: boolean
}

export function LoadingState({
  label = 'Loading...',
  className,
  fullHeight = false,
}: LoadingStateProps) {
  return (
    <div
      role="status"
      aria-live="polite"
      className={cn(
        'flex flex-col items-center justify-center gap-3 rounded-xl border border-line bg-surface p-8 text-center',
        fullHeight && 'min-h-[320px]',
        className,
      )}
    >
      <Loader2 className="h-6 w-6 animate-spin text-accent" aria-hidden="true" />
      <p className="text-sm text-ink-secondary">{label}</p>
    </div>
  )
}
