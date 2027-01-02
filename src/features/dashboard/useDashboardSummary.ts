import { useQuery } from '@tanstack/react-query'
import { fetchDashboardSummary } from './dashboardApi'

export function useDashboardSummary() {
  return useQuery({
    queryKey: ['dashboard', 'summary'],
    queryFn: fetchDashboardSummary,
  })
}
