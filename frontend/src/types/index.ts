export interface Stats {
  totalBooks: number
  borrowedCount: number
  availableCount: number
  utilizationRate: number
}

export interface TrendData {
  date: string
  count: number
}

export interface BookRank {
  title: string
  author: string
  borrowCount: number
}

export interface CategoryData {
  category: string
  count: number
}

export interface KeywordData {
  word: string
  count: number
}

export interface DashboardData {
  stats: Stats
  borrowTrend: TrendData[]
  topBooks: BookRank[]
  categoryDistribution: CategoryData[]
  keywords: KeywordData[]
}

