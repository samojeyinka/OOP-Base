import { ArrowRight, Boxes, Code2, ShieldCheck } from 'lucide-react'
import { Link } from 'react-router-dom'
import { Badge, Card } from '../components/common'
import { ROUTES } from '../lib/routes'

const highlights = [
  {
    icon: Boxes,
    title: 'Structured OOP Paths',
    description:
      'Progress methodically from classes and constructors to polymorphism, composition, magic methods, and design challenges.',
  },
  {
    icon: Code2,
    title: 'Hands-On Python Coding',
    description:
      'Solve implementation-first exercises directly in the browser with clear requirements, examples, and targeted hints.',
  },
  {
    icon: ShieldCheck,
    title: 'Automated Evaluation',
    description:
      'Validate both expected behaviour and object-oriented structure against isolated test suites.',
  },
]

export function HomePage() {
  return (
    <div className="space-y-10">
      <section className="rounded-2xl border border-line bg-surface p-8 sm:p-10">
        <Badge variant="success">Python OOP Platform</Badge>
        <h1 className="mt-4 max-w-2xl text-3xl font-semibold tracking-tight text-ink sm:text-4xl">
          Master Python object-oriented design through real implementations.
        </h1>
        <p className="mt-4 max-w-2xl text-base leading-relaxed text-ink-secondary">
          OOP-Base replaces passive theory quizzes with focused coding challenges built specifically
          around classes, encapsulation, inheritance, abstraction, and clean object design.
        </p>

        <div className="mt-7 flex flex-wrap items-center gap-3">
          <Link
            to={ROUTES.paths}
            className="inline-flex h-11 items-center justify-center gap-2 rounded-lg bg-accent px-5 text-sm font-medium text-slate-950 transition-colors hover:bg-accent-hover"
          >
            Explore Learning Paths
            <ArrowRight className="h-4 w-4" aria-hidden="true" />
          </Link>
          <Link
            to={ROUTES.exercises}
            className="inline-flex h-11 items-center justify-center rounded-lg border border-line bg-elevated px-5 text-sm font-medium text-ink transition-colors hover:border-line-strong hover:bg-hover"
          >
            Browse Exercises
          </Link>
        </div>
      </section>

      <section className="grid gap-4 md:grid-cols-3">
        {highlights.map(({ icon: Icon, title, description }) => (
          <Card key={title} className="space-y-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-lg border border-line bg-elevated text-accent">
              <Icon className="h-5 w-5" aria-hidden="true" />
            </div>
            <h2 className="text-base font-semibold text-ink">{title}</h2>
            <p className="text-sm leading-relaxed text-ink-secondary">{description}</p>
          </Card>
        ))}
      </section>

      <section className="rounded-xl border border-line bg-surface p-6">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="space-y-1">
            <h2 className="text-sm font-semibold text-ink">Progressive difficulty levels</h2>
            <p className="text-sm text-ink-secondary">
              Every topic builds steadily from fundamentals to full object-oriented architecture.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <Badge variant="beginner">Beginner</Badge>
            <Badge variant="intermediate">Intermediate</Badge>
            <Badge variant="advanced">Advanced</Badge>
          </div>
        </div>
      </section>
    </div>
  )
}
