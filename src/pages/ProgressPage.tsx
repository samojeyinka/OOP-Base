import { TrendingUp } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function ProgressPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Progress"
        description="Review your completed topics, submission outcomes, and mastery breakdown."
      />
      <EmptyState
        icon={<TrendingUp className="h-5 w-5" aria-hidden="true" />}
        title="No progress recorded yet"
        description="Submission history and learning path completion metrics will populate here as you solve exercises."
      />
    </div>
  )
}
