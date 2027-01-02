import { Boxes } from 'lucide-react'
import { EmptyState, PageHeader } from '../components/common'

export function PathsPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Topics"
        description="Structured Python OOP topics covering core fundamentals through advanced design challenges."
      />
      <EmptyState
        icon={<Boxes className="h-5 w-5" aria-hidden="true" />}
        title="Topic catalog is coming next"
        description="Dedicated topic pages and problem breakdowns will appear here when the problems catalog is connected."
      />
    </div>
  )
}
