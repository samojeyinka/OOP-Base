export type SubmissionStatus =
  | 'Pending'
  | 'Accepted'
  | 'Wrong Answer'
  | 'Syntax Error'
  | 'Runtime Error'
  | 'Time Limit Exceeded'

export interface CreateSubmissionPayload {
  problem_slug: string
  code: string
}

export interface SubmissionRecord {
  id: string
  user_id: string
  problem_slug: string
  problem_title: string
  topic_slug: string
  difficulty: 'beginner' | 'intermediate' | 'advanced'
  code: string
  status: SubmissionStatus
  passed_tests: number
  total_tests: number
  execution_time_ms: number | null
  summary: string
  error_message: string | null
  submitted_at: string
}

export interface SubmissionListResponse {
  items: SubmissionRecord[]
  total: number
  page: number
  page_size: number
}
