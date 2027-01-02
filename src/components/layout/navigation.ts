import { Boxes, Code2, LayoutDashboard, TrendingUp } from 'lucide-react'
import { ROUTES } from '../../lib/routes'
import type { NavItem } from '../../types/navigation'

export const PRIMARY_NAV_ITEMS: NavItem[] = [
  { label: 'Dashboard', to: ROUTES.dashboard, icon: LayoutDashboard },
  { label: 'Topics', to: ROUTES.topics, icon: Boxes },
  { label: 'Problems', to: ROUTES.problems, icon: Code2 },
  { label: 'Progress', to: ROUTES.progress, icon: TrendingUp },
]
