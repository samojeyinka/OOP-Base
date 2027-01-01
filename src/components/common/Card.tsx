import type { HTMLAttributes } from 'react'
import { cn } from '../../lib/cn'

export interface CardProps extends HTMLAttributes<HTMLDivElement> {
  interactive?: boolean
}

export function Card({ interactive = false, className, children, ...props }: CardProps) {
  return (
    <div
      className={cn(
        'rounded-xl border border-line bg-surface p-5 transition-colors',
        interactive && 'hover:border-line-strong hover:bg-elevated',
        className,
      )}
      {...props}
    >
      {children}
    </div>
  )
}
