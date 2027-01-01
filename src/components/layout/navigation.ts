import { Boxes, Code2, LayoutDashboard, TrendingUp } from 'lucide-react'
import { ROUTES } from '../../lib/routes'
import type { NavItem } from '../../types/navigation'

export const PRIMARY_NAV_ITEMS: NavItem[] = [
  { label: 'Dashboard', to: ROUTES.dashboard, icon: LayoutDashboard },
  { label: 'Learning Paths', to: ROUTES.paths, icon: Boxes },
  { label: 'Exercises', to: ROUTES.exercises, icon: Code2 },
  { label: 'Progress', to: ROUTES.progress, icon: TrendingUp },
]
