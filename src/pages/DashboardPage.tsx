import { LayoutDashboard } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function DashboardPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Dashboard"
        description="Track your learning momentum, active paths, and recent exercise activity."
      />
      <EmptyState
        icon={<LayoutDashboard className="h-5 w-5" aria-hidden="true" />}
        title="Dashboard is ready for data"
        description="Your progress cards, completed exercises, and recent submissions will appear here once connected to the backend."
      />
    </div>
  )
}
