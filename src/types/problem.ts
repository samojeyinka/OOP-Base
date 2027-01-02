import type { DifficultyLevel } from './dashboard'

export interface TopicSummary {
  order: number
  slug: string
  title: string
  description: string
  level: DifficultyLevel
  problem_count: number
  target_problem_count: number
}

export interface ProblemExample {
  input: string
  output: string
  explanation: string
}

export interface ProblemSummary {
  id: string
  slug: string
  title: string
  topic_slug: string
  topic_title: string
  difficulty: DifficultyLevel
  concepts: string[]
  summary: string
  estimated_minutes: number
}

export interface ProblemDetail extends ProblemSummary {
  description: string
  requirements: string[]
  starter_code: string
  expected_behavior: string[]
  examples: ProblemExample[]
  hints: string[]
}

export interface ProblemListResponse {
  items: ProblemSummary[]
  total: number
  page: number
  page_size: number
}

export interface ProblemQueryParams {
  topic?: string
  difficulty?: DifficultyLevel
  search?: string
  page?: number
  page_size?: number
}
