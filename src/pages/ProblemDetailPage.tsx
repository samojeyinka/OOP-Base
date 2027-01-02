import { ArrowLeft, CheckCircle2, Clock } from 'lucide-react'
import { Link, useParams } from 'react-router-dom'
import { Badge, Card, ErrorState, LoadingState } from '../components/common'
import { ExamplesList } from '../features/problems/components/ExamplesList'
import { HintsPanel } from '../features/problems/components/HintsPanel'
import { ProblemNavigation } from '../features/problems/components/ProblemNavigation'
import { StarterCodePreview } from '../features/problems/components/StarterCodePreview'
import { useProblemDetail, useProblems } from '../features/problems/useProblems'
import { ApiClientError } from '../lib/apiError'
import { ROUTES } from '../lib/routes'

export function ProblemDetailPage() {
  const { slug = '' } = useParams<{ slug: string }>()
  const { data: problem, isLoading, isError, error, refetch } = useProblemDetail(slug)
  const { data: problemList } = useProblems({ page: 1, page_size: 100 })

  if (isLoading) {
    return <LoadingState label="Loading problem..." fullHeight />
  }

  if (isError || !problem) {
    const isNotFound = error instanceof ApiClientError && error.status === 404
    return (
      <div className="space-y-4">
        <Link
          to={ROUTES.problems}
          className="inline-flex items-center gap-1.5 text-sm font-medium text-ink-secondary hover:text-ink"
        >
          <ArrowLeft className="h-4 w-4" aria-hidden="true" />
          Back to Problems
        </Link>
        <ErrorState
          title={isNotFound ? 'Problem not found' : 'Unable to load problem'}
          message={
            error instanceof ApiClientError
              ? error.message
              : 'Could not retrieve this problem right now.'
          }
          onRetry={
            isNotFound
              ? undefined
              : () => {
                  void refetch()
                }
          }
          action={
            isNotFound ? (
              <Link
                to={ROUTES.problems}
                className="inline-flex h-9 items-center justify-center rounded-lg border border-line bg-surface px-4 text-sm font-medium text-ink hover:border-line-strong hover:bg-hover"
              >
                Browse all problems
              </Link>
            ) : undefined
          }
        />
      </div>
    )
  }

  const orderedItems = problemList?.items ?? []
  const currentIndex = orderedItems.findIndex((item) => item.slug === problem.slug)
  const previousProblem = currentIndex > 0 ? orderedItems[currentIndex - 1] : null
  const nextProblem =
    currentIndex >= 0 && currentIndex < orderedItems.length - 1
      ? orderedItems[currentIndex + 1]
      : null

  return (
    <div className="space-y-8">
      <header className="space-y-4 border-b border-line pb-6">
        <div className="flex flex-wrap items-center gap-2 text-xs text-ink-muted">
          <Link to={ROUTES.problems} className="hover:text-ink">
            Problems
          </Link>
          <span>/</span>
          <Link
            to={`${ROUTES.problems}?topic=${encodeURIComponent(problem.topic_slug)}`}
            className="hover:text-ink"
          >
            {problem.topic_title}
          </Link>
        </div>

        <div className="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
          <div className="space-y-2">
            <h1 className="text-2xl font-semibold tracking-tight text-ink sm:text-3xl">
              {problem.title}
            </h1>
            <p className="max-w-2xl text-sm text-ink-secondary">{problem.summary}</p>
          </div>

          <div className="flex shrink-0 items-center gap-2">
            <Badge variant={problem.difficulty}>{problem.difficulty}</Badge>
            <span className="inline-flex items-center gap-1 rounded-md border border-line bg-surface px-2 py-0.5 font-mono text-xs text-ink-muted">
              <Clock className="h-3.5 w-3.5" aria-hidden="true" />
              {problem.estimated_minutes}m
            </span>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-1.5">
          {problem.concepts.map((concept) => (
            <span
              key={concept}
              className="rounded-md border border-line bg-surface px-2 py-0.5 font-mono text-xs text-ink-secondary"
            >
              {concept}
            </span>
          ))}
        </div>
      </header>

      <div className="grid gap-8 lg:grid-cols-12">
        <div className="space-y-8 lg:col-span-7">
          <section className="space-y-3">
            <h2 className="text-base font-semibold text-ink">Description</h2>
            <p className="text-sm leading-relaxed text-ink-secondary">{problem.description}</p>
          </section>

          <section className="space-y-3">
            <h2 className="text-base font-semibold text-ink">Requirements</h2>
            <Card className="p-5">
              <ul className="space-y-2.5">
                {problem.requirements.map((requirement) => (
                  <li key={requirement} className="flex items-start gap-2.5 text-sm text-ink-secondary">
                    <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-accent" aria-hidden="true" />
                    <span>{requirement}</span>
                  </li>
                ))}
              </ul>
            </Card>
          </section>

          <section className="space-y-3">
            <h2 className="text-base font-semibold text-ink">Expected behaviour</h2>
            <ul className="list-disc space-y-1.5 pl-5 text-sm text-ink-secondary">
              {problem.expected_behavior.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>

          <section className="space-y-3">
            <h2 className="text-base font-semibold text-ink">Examples</h2>
            <ExamplesList examples={problem.examples} />
          </section>

          {problem.hints.length > 0 ? (
            <section className="space-y-3">
              <h2 className="text-base font-semibold text-ink">Hints</h2>
              <HintsPanel hints={problem.hints} />
            </section>
          ) : null}
        </div>

        <aside className="space-y-4 lg:col-span-5">
          <div className="space-y-3 lg:sticky lg:top-24">
            <h2 className="text-base font-semibold text-ink">Starter code</h2>
            <StarterCodePreview code={problem.starter_code} />
            <Card className="bg-elevated p-4">
              <p className="text-xs leading-relaxed text-ink-secondary">
                Copy the starter template above or get ready to edit and submit directly in the
                browser once the interactive Python editor is enabled.
              </p>
            </Card>
          </div>
        </aside>
      </div>

      <ProblemNavigation previous={previousProblem} next={nextProblem} />
    </div>
  )
}
