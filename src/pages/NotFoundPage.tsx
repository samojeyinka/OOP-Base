import { Link } from 'react-router-dom'
import { ErrorState } from '../components/common'
import { ROUTES } from '../lib/routes'

export function NotFoundPage() {
  return (
    <div className="py-12">
      <ErrorState
        title="Page not found"
        message="The route you requested does not exist or has been moved."
        action={
          <Link
            to={ROUTES.home}
            className="inline-flex h-9 items-center justify-center rounded-lg border border-line bg-surface px-4 text-sm font-medium text-ink transition-colors hover:border-line-strong hover:bg-hover"
          >
            Back to home
          </Link>
        }
      />
    </div>
  )
}
