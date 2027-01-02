import { apiClient } from '../../lib/apiClient'
import type { DifficultyLevel } from '../../types/dashboard'
import type {
  ProblemDetail,
  ProblemListResponse,
  ProblemQueryParams,
  TopicSummary,
} from '../../types/problem'

export async function fetchTopics(level?: DifficultyLevel): Promise<TopicSummary[]> {
  const response = await apiClient.get<TopicSummary[]>('/topics', {
    params: level ? { level } : undefined,
  })
  return response.data
}

export async function fetchProblems(params: ProblemQueryParams): Promise<ProblemListResponse> {
  const response = await apiClient.get<ProblemListResponse>('/problems', { params })
  return response.data
}

export async function fetchProblemBySlug(slug: string): Promise<ProblemDetail> {
  const response = await apiClient.get<ProblemDetail>(`/problems/${encodeURIComponent(slug)}`)
  return response.data
}
