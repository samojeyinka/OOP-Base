import { cn } from '../../../lib/cn'

export type ProgressTone = 'accent' | 'warning' | 'danger' | 'info'

export interface ProgressBarProps {
  value: number
  max: number
  tone?: ProgressTone
  className?: string
  label?: string
}

const toneClasses: Record<ProgressTone, string> = {
  accent: 'bg-accent',
  warning: 'bg-warning',
  danger: 'bg-danger',
  info: 'bg-info',
}

export function ProgressBar({
  value,
  max,
  tone = 'accent',
  className,
  label,
}: ProgressBarProps) {
  const percentage = max > 0 ? Math.min(100, Math.max(0, (value / max) * 100)) : 0

  return (
    <div
      role="progressbar"
      aria-label={label}
      aria-valuemin={0}
      aria-valuemax={max}
      aria-valuenow={value}
      className={cn('h-1.5 w-full overflow-hidden rounded-full bg-elevated', className)}
    >
      <div
        className={cn('h-full rounded-full transition-all duration-300', toneClasses[tone])}
        style={{ width: `${percentage}%` }}
      />
    </div>
  )
}
