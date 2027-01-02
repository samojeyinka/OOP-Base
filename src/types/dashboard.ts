export type DifficultyLevel = 'beginner' | 'intermediate' | 'advanced'

export type SubmissionVerdict =
  | 'Accepted'
  | 'Wrong Answer'
  | 'Syntax Error'
  | 'Runtime Error'
  | 'Time Limit Exceeded'

export interface OverallProgress {
  solved_problems: number
  in_progress_problems: number
  total_problems: number
  topics_started: number
  total_topics: number
  completion_percentage: number
}

export interface DifficultyProgress {
  difficulty: DifficultyLevel
  solved: number
  total: number
}

export interface TopicProgress {
  order: number
  slug: string
  title: string
  description: string
  level: DifficultyLevel
  solved: number
  in_progress: number
  total: number
}

export interface RecentActivityItem {
  problem_slug: string
  problem_title: string
  topic_title: string
  difficulty: DifficultyLevel
  status: SubmissionVerdict
  submitted_at: string
}

export interface DashboardSummary {
  overall: OverallProgress
  difficulty_breakdown: DifficultyProgress[]
  topics: TopicProgress[]
  recent_activity: RecentActivityItem[]
}
