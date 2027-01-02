import { Clock } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge, Card, EmptyState } from '../../../components/common'
import type { BadgeVariant } from '../../../components/common'
import { ROUTES } from '../../../lib/routes'
import type { RecentActivityItem, SubmissionVerdict } from '../../../types/dashboard'

const statusVariants: Record<SubmissionVerdict, BadgeVariant> = {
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

export interface RecentActivityCardProps {
  items: RecentActivityItem[]
}

export function RecentActivityCard({ items }: RecentActivityCardProps) {
  return (
    <Card className="space-y-5 p-6">
      <div className="space-y-1">
        <h2 className="text-base font-semibold text-ink">Recent activity</h2>
        <p className="text-xs text-ink-secondary">Your latest problem submissions.</p>
      </div>

      {items.length === 0 ? (
        <EmptyState
          icon={<Clock className="h-5 w-5" aria-hidden="true" />}
          title="No submissions yet"
          description="Pick a problem to run your first Python OOP solution and track your results here."
          className="py-8"
          action={
            <Link
              to={ROUTES.problems}
              className="inline-flex h-8 items-center justify-center rounded-md border border-line bg-elevated px-3 text-xs font-medium text-ink transition-colors hover:border-line-strong hover:bg-hover"
            >
              Browse Problems
            </Link>
          }
        />
      ) : (
        <ul className="divide-y divide-line">
          {items.map((item) => (
            <li
              key={`${item.problem_slug}-${item.submitted_at}`}
              className="flex flex-col gap-2 py-3 first:pt-0 last:pb-0 sm:flex-row sm:items-center sm:justify-between"
            >
              <div className="min-w-0 space-y-0.5">
                <p className="truncate text-sm font-medium text-ink">{item.problem_title}</p>
                <p className="text-xs text-ink-secondary">
                  {item.topic_title} · {formatTimestamp(item.submitted_at)}
                </p>
              </div>
              <div className="flex shrink-0 items-center gap-2">
                <Badge variant={item.difficulty}>{item.difficulty}</Badge>
                <Badge variant={statusVariants[item.status]}>{item.status}</Badge>
              </div>
            </li>
          ))}
        </ul>
      )}
    </Card>
  )
}
