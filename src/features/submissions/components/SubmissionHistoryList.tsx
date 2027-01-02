import { History } from 'lucide-react'
import { Badge, Card } from '../../../components/common'
import type { BadgeVariant } from '../../../components/common'
import type { SubmissionRecord, SubmissionStatus } from '../../../types/submission'

const STATUS_VARIANTS: Record<SubmissionStatus, BadgeVariant> = {
  Pending: 'info',
  Accepted: 'success',
  'Wrong Answer': 'error',
  'Syntax Error': 'error',
  'Runtime Error': 'warning',
  'Time Limit Exceeded': 'warning',
}

function formatTimestamp(value: string): string {
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) {
    return value
  }
  return date.toLocaleDateString(undefined, {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  })
}

export interface SubmissionHistoryListProps {
  items: SubmissionRecord[]
}

export function SubmissionHistoryList({ items }: SubmissionHistoryListProps) {
  if (items.length === 0) {
    return null
  }

  return (
    <Card className="space-y-3 p-4">
      <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-wider text-ink-muted">
        <History className="h-3.5 w-3.5" aria-hidden="true" />
        <span>Recent submissions</span>
      </div>

      <ul className="divide-y divide-line">
        {items.slice(0, 5).map((item) => (
          <li
            key={item.id}
            className="flex flex-wrap items-center justify-between gap-2 py-2.5 first:pt-0 last:pb-0"
          >
            <div className="min-w-0 space-y-0.5">
              <div className="flex items-center gap-2">
                <Badge variant={STATUS_VARIANTS[item.status]}>{item.status}</Badge>
                {item.execution_time_ms !== null ? (
                  <span className="font-mono text-[11px] text-ink-muted">
                    {item.execution_time_ms}ms
                  </span>
                ) : null}
              </div>
              <p className="truncate text-xs text-ink-secondary">{item.summary}</p>
            </div>
            <span className="font-mono text-[11px] text-ink-muted">
              {formatTimestamp(item.submitted_at)}
            </span>
          </li>
        ))}
      </ul>
    </Card>
  )
}
