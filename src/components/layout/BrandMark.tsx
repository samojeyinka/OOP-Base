import { Terminal } from 'lucide-react'
import { Link } from 'react-router-dom'
import { ROUTES } from '../../lib/routes'

export function BrandMark() {
  return (
    <Link to={ROUTES.home} className="inline-flex items-center gap-2.5 text-ink hover:opacity-90">
      <span className="flex h-8 w-8 items-center justify-center rounded-lg border border-accent/30 bg-accent-soft text-accent">
        <Terminal className="h-4 w-4" aria-hidden="true" />
      </span>
      <span className="font-mono text-sm font-semibold tracking-tight">
        OOP<span className="text-accent">-Base</span>
      </span>
    </Link>
  )
}
