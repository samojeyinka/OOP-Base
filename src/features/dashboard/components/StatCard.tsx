import type { LucideIcon } from 'lucide-react'
import { Card } from '../../../components/common'

export interface StatCardProps {
  label: string
  value: string
  helper: string
  icon: LucideIcon
}

export function StatCard({ label, value, helper, icon: Icon }: StatCardProps) {
  return (
    <Card className="space-y-3 p-5">
      <div className="flex items-center justify-between">
        <span className="text-xs font-medium uppercase tracking-wide text-ink-muted">
          {label}
        </span>
        <span className="flex h-8 w-8 items-center justify-center rounded-lg border border-line bg-elevated text-accent">
          <Icon className="h-4 w-4" aria-hidden="true" />
        </span>
      </div>
      <div className="space-y-0.5">
        <p className="font-mono text-2xl font-semibold tracking-tight text-ink">{value}</p>
        <p className="text-xs text-ink-secondary">{helper}</p>
      </div>
    </Card>
  )
}
