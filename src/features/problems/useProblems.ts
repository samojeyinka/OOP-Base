import { useQuery } from '@tanstack/react-query'
import type { DifficultyLevel } from '../../types/dashboard'
import type { ProblemQueryParams } from '../../types/problem'
import { fetchProblemBySlug, fetchProblems, fetchTopics } from './problemsApi'

export function useTopics(level?: DifficultyLevel) {
  return useQuery({
    queryKey: ['topics', level ?? 'all'],
    queryFn: () => fetchTopics(level),
  })
}

export function useProblems(params: ProblemQueryParams) {
  return useQuery({
    queryKey: ['problems', params],
    queryFn: () => fetchProblems(params),
  })
}

export function useProblemDetail(slug: string) {
  return useQuery({
    queryKey: ['problems', 'detail', slug],
    queryFn: () => fetchProblemBySlug(slug),
    enabled: Boolean(slug),
  })
}
