import { useState } from 'react'
import { Boxes } from 'lucide-react'
import { EmptyState, ErrorState, LoadingState, PageHeader } from '../components/common'
import { TopicCard } from '../features/problems/components/TopicCard'
import { useTopics } from '../features/problems/useProblems'
import { ApiClientError } from '../lib/apiError'
import { cn } from '../lib/cn'
import type { DifficultyLevel } from '../types/dashboard'

const LEVEL_TABS: Array<{ value: DifficultyLevel | 'all'; label: string }> = [
  { value: 'all', label: 'All levels' },
  { value: 'beginner', label: 'Beginner' },
  { value: 'intermediate', label: 'Intermediate' },
  { value: 'advanced', label: 'Advanced' },
]

export function PathsPage() {
  const [selectedLevel, setSelectedLevel] = useState<DifficultyLevel | 'all'>('all')
  const { data: topics, isLoading, isError, error, refetch } = useTopics(
    selectedLevel === 'all' ? undefined : selectedLevel,
  )

  return (
    <div className="space-y-6">
      <PageHeader
        title="Topics"
        description="Structured Python OOP topics covering core fundamentals through advanced design challenges."
        actions={
          <div className="flex flex-wrap gap-1.5" role="group" aria-label="Filter topics by level">
            {LEVEL_TABS.map((tab) => {
              const isSelected = selectedLevel === tab.value
              return (
                <button
                  key={tab.value}
                  type="button"
                  onClick={() => setSelectedLevel(tab.value)}
                  className={cn(
                    'h-8 rounded-md border px-3 text-xs font-medium transition-colors cursor-pointer',
                    isSelected
                      ? 'border-accent/40 bg-accent-soft text-accent'
                      : 'border-line bg-surface text-ink-secondary hover:border-line-strong hover:text-ink',
                  )}
                >
                  {tab.label}
                </button>
              )
            })}
          </div>
        }
      />

      {isLoading ? (
        <LoadingState label="Loading topics..." fullHeight />
      ) : isError || !topics ? (
        <ErrorState
          title="Unable to load topics"
          message={
            error instanceof ApiClientError
              ? error.message
              : 'Could not retrieve the topic catalog right now.'
          }
          onRetry={() => {
            void refetch()
          }}
        />
      ) : topics.length === 0 ? (
        <EmptyState
          icon={<Boxes className="h-5 w-5" aria-hidden="true" />}
          title="No topics match this filter"
          description="Try choosing another difficulty level to view available OOP topics."
        />
      ) : (
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {topics.map((topic) => (
            <TopicCard key={topic.slug} topic={topic} />
          ))}
        </div>
      )}
    </div>
  )
}
