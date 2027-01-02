import { Code2 } from 'lucide-react'
import { useSearchParams } from 'react-router-dom'
import { Button, EmptyState, ErrorState, LoadingState, PageHeader } from '../components/common'
import { ProblemFilters } from '../features/problems/components/ProblemFilters'
import { ProblemTable } from '../features/problems/components/ProblemTable'
import { useProblems, useTopics } from '../features/problems/useProblems'
import { ApiClientError } from '../lib/apiError'
import type { DifficultyLevel } from '../types/dashboard'

function parseDifficulty(value: string | null): DifficultyLevel | 'all' {
  if (value === 'beginner' || value === 'intermediate' || value === 'advanced') {
    return value
  }
  return 'all'
}

export function ExercisesPage() {
  const [searchParams, setSearchParams] = useSearchParams()
  const search = searchParams.get('search') ?? ''
  const topic = searchParams.get('topic') ?? ''
  const difficulty = parseDifficulty(searchParams.get('difficulty'))

  const { data: topics = [] } = useTopics()
  const { data, isLoading, isError, error, refetch } = useProblems({
    topic: topic || undefined,
    difficulty: difficulty === 'all' ? undefined : difficulty,
    search: search.trim() || undefined,
    page: 1,
    page_size: 50,
  })

  function updateParam(key: string, value: string) {
    const next = new URLSearchParams(searchParams)
    if (value && value !== 'all') {
      next.set(key, value)
    } else {
      next.delete(key)
    }
    setSearchParams(next, { replace: true })
  }

  function resetFilters() {
    setSearchParams({}, { replace: true })
  }

  return (
    <div className="space-y-6">
      <PageHeader
        title="Problems"
        description="Search and filter practical Python OOP problems by topic, concept, and difficulty."
        actions={
          data ? (
            <span className="font-mono text-xs text-ink-muted">
              {data.total} {data.total === 1 ? 'problem' : 'problems'}
            </span>
          ) : null
        }
      />

      <ProblemFilters
        search={search}
        topic={topic}
        difficulty={difficulty}
        topics={topics}
        onSearchChange={(value) => updateParam('search', value)}
        onTopicChange={(value) => updateParam('topic', value)}
        onDifficultyChange={(value) => updateParam('difficulty', value)}
        onReset={resetFilters}
      />

      {isLoading ? (
        <LoadingState label="Loading problems..." fullHeight />
      ) : isError || !data ? (
        <ErrorState
          title="Unable to load problems"
          message={
            error instanceof ApiClientError
              ? error.message
              : 'Could not retrieve the problems list right now.'
          }
          onRetry={() => {
            void refetch()
          }}
        />
      ) : data.items.length === 0 ? (
        <EmptyState
          icon={<Code2 className="h-5 w-5" aria-hidden="true" />}
          title="No matching problems"
          description="Try broadening your search query or clearing active topic and difficulty filters."
          action={
            <Button variant="secondary" size="sm" onClick={resetFilters}>
              Reset filters
            </Button>
          }
        />
      ) : (
        <ProblemTable problems={data.items} />
      )}
    </div>
  )
}
