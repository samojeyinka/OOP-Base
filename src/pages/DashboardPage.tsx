import { Activity, Boxes, CheckCircle2, Target } from 'lucide-react'
import { ErrorState, LoadingState } from '../components/common'
import { useAuth } from '../features/auth/useAuth'
import { DifficultyBreakdownCard } from '../features/dashboard/components/DifficultyBreakdownCard'
import { RecentActivityCard } from '../features/dashboard/components/RecentActivityCard'
import { StatCard } from '../features/dashboard/components/StatCard'
import { TopicsOverviewCard } from '../features/dashboard/components/TopicsOverviewCard'
import { WelcomeHeader } from '../features/dashboard/components/WelcomeHeader'
import { useDashboardSummary } from '../features/dashboard/useDashboardSummary'
import { ApiClientError } from '../lib/apiError'

export function DashboardPage() {
  const { user } = useAuth()
  const { data, isLoading, isError, error, refetch } = useDashboardSummary()

  if (isLoading) {
    return <LoadingState label="Loading your dashboard..." fullHeight />
  }

  if (isError || !data) {
    const message =
      error instanceof ApiClientError
        ? error.message
        : 'Unable to load your dashboard right now. Please try again.'
    return (
      <ErrorState
        title="Dashboard unavailable"
        message={message}
        onRetry={() => {
          void refetch()
        }}
      />
    )
  }

  const { overall, difficulty_breakdown, topics, recent_activity } = data

  return (
    <div className="space-y-6">
      <WelcomeHeader
        fullName={user?.full_name ?? 'Developer'}
        solved={overall.solved_problems}
        total={overall.total_problems}
        completionPercentage={overall.completion_percentage}
      />

      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard
          label="Solved"
          value={`${overall.solved_problems}`}
          helper={`of ${overall.total_problems} total problems`}
          icon={CheckCircle2}
        />
        <StatCard
          label="In Progress"
          value={`${overall.in_progress_problems}`}
          helper="attempted but unsolved"
          icon={Activity}
        />
        <StatCard
          label="Topics Started"
          value={`${overall.topics_started} / ${overall.total_topics}`}
          helper="active OOP topics"
          icon={Boxes}
        />
        <StatCard
          label="Completion"
          value={`${overall.completion_percentage.toFixed(0)}%`}
          helper="overall track progress"
          icon={Target}
        />
      </section>

      <section className="grid gap-6 lg:grid-cols-12">
        <div className="lg:col-span-5">
          <DifficultyBreakdownCard items={difficulty_breakdown} />
        </div>
        <div className="lg:col-span-7">
          <RecentActivityCard items={recent_activity} />
        </div>
      </section>

      <TopicsOverviewCard topics={topics} />
    </div>
  )
}
