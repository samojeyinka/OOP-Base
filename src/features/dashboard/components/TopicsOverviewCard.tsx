import { ArrowRight } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge, Card } from '../../../components/common'
import { ROUTES } from '../../../lib/routes'
import type { TopicProgress } from '../../../types/dashboard'
import { ProgressBar } from './ProgressBar'

export interface TopicsOverviewCardProps {
  topics: TopicProgress[]
}

export function TopicsOverviewCard({ topics }: TopicsOverviewCardProps) {
  return (
    <Card className="space-y-5 p-6">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
        <div className="space-y-1">
          <h2 className="text-base font-semibold text-ink">OOP Topics</h2>
          <p className="text-xs text-ink-secondary">
            Eleven progressive topics covering 55 practical Python OOP problems.
          </p>
        </div>
        <Link
          to={ROUTES.topics}
          className="inline-flex items-center gap-1 text-xs font-medium text-accent hover:underline"
        >
          View all topics
          <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
        </Link>
      </div>

      <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-3">
        {topics.map((topic) => (
          <Link
            key={topic.slug}
            to={`${ROUTES.problems}?topic=${encodeURIComponent(topic.slug)}`}
            className="group flex flex-col justify-between gap-4 rounded-xl border border-line bg-elevated p-4 transition-colors hover:border-line-strong hover:bg-hover"
          >
            <div className="space-y-2.5">
              <div className="flex items-center justify-between gap-2">
                <span className="font-mono text-xs text-ink-muted">
                  {String(topic.order).padStart(2, '0')}
                </span>
                <Badge variant={topic.level}>{topic.level}</Badge>
              </div>
              <div className="space-y-1">
                <h3 className="text-sm font-semibold text-ink transition-colors group-hover:text-accent">
                  {topic.title}
                </h3>
                <p className="line-clamp-2 text-xs leading-relaxed text-ink-secondary">
                  {topic.description}
                </p>
              </div>
            </div>

            <div className="space-y-1.5">
              <div className="flex items-center justify-between font-mono text-[11px] text-ink-muted">
                <span>
                  {topic.solved} / {topic.total} solved
                </span>
                <span>{topic.in_progress} active</span>
              </div>
              <ProgressBar
                value={topic.solved}
                max={topic.total}
                tone={topic.level === 'advanced' ? 'danger' : topic.level === 'intermediate' ? 'warning' : 'accent'}
                label={`${topic.title} progress`}
              />
            </div>
          </Link>
        ))}
      </div>
    </Card>
  )
}
