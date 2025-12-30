import axios from 'axios'
import { DashboardData } from '../types'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

// 获取大屏数据
export async function fetchDashboardData(): Promise<DashboardData> {
  try {
    const response = await api.get<DashboardData>('/dashboard')
    return response.data
  } catch (error) {
    console.error('API请求失败，使用模拟数据')
    // 返回模拟数据（开发阶段使用）
    return getMockData()
  }
}

// 模拟数据（后端未就绪时使用）
function getMockData(): DashboardData {
  return {
    stats: {
      totalBooks: 12580,
      borrowedCount: 3420,
      availableCount: 9160,
      utilizationRate: 72.3
    },
    borrowTrend: [
      { date: '1月', count: 320 },
      { date: '2月', count: 280 },
      { date: '3月', count: 450 },
      { date: '4月', count: 520 },
      { date: '5月', count: 480 },
      { date: '6月', count: 380 },
      { date: '7月', count: 220 },
      { date: '8月', count: 180 },
      { date: '9月', count: 560 },
      { date: '10月', count: 620 },
      { date: '11月', count: 580 },
      { date: '12月', count: 410 }
    ],
    topBooks: [
      { title: '数据结构与算法', author: '严蔚敏', borrowCount: 156 },
      { title: 'Python编程从入门到实践', author: 'Eric Matthes', borrowCount: 142 },
      { title: '深入理解计算机系统', author: 'Bryant', borrowCount: 128 },
      { title: '机器学习', author: '周志华', borrowCount: 115 },
      { title: '高等数学', author: '同济大学', borrowCount: 108 },
      { title: '线性代数', author: '同济大学', borrowCount: 96 },
      { title: 'Java核心技术', author: 'Cay Horstmann', borrowCount: 89 },
      { title: '计算机网络', author: '谢希仁', borrowCount: 82 },
      { title: '操作系统概念', author: 'Silberschatz', borrowCount: 75 },
      { title: '数据库系统概论', author: '王珊', borrowCount: 68 }
    ],
    categoryDistribution: [
      { category: '计算机', count: 2850 },
      { category: '文学', count: 2120 },
      { category: '经济管理', count: 1890 },
      { category: '数学', count: 1560 },
      { category: '外语', count: 1340 },
      { category: '艺术', count: 980 },
      { category: '历史', count: 870 },
      { category: '其他', count: 970 }
    ],
    keywords: [
      { word: 'Python', count: 180 },
      { word: '算法', count: 156 },
      { word: '数据分析', count: 142 },
      { word: '机器学习', count: 128 },
      { word: '人工智能', count: 115 },
      { word: '编程', count: 108 },
      { word: '数据库', count: 96 },
      { word: '网络', count: 89 },
      { word: '设计模式', count: 82 },
      { word: '云计算', count: 75 },
      { word: '大数据', count: 68 },
      { word: '深度学习', count: 62 },
      { word: 'Java', count: 58 },
      { word: '前端', count: 52 },
      { word: '后端', count: 48 }
    ]
  }
}

// 获取图书列表
export async function fetchBooks(page = 1, pageSize = 20, search?: string) {
  try {
    const params = new URLSearchParams({ page: String(page), page_size: String(pageSize) })
    if (search) params.append('search', search)
    const response = await api.get(`/books?${params}`)
    return response.data
  } catch (error) {
    console.error('获取图书列表失败')
    return { total: 0, page: 1, page_size: 20, total_pages: 0, items: [] }
  }
}

// 获取图书详情
export async function fetchBookDetail(bookId: string) {
  const response = await api.get(`/books/${bookId}`)
  return response.data
}

// 导出CSV
export async function exportBooksCSV(search?: string) {
  const params = search ? `?search=${encodeURIComponent(search)}` : ''
  const response = await api.get(`/books/export/csv${params}`, { responseType: 'blob' })

  // 创建下载链接
  const blob = new Blob([response.data], { type: 'text/csv;charset=utf-8;' })
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = 'books_export.csv'
  link.click()
  window.URL.revokeObjectURL(url)
}

// 获取借阅趋势预测
export async function fetchBorrowPrediction() {
  try {
    const response = await api.get('/prediction/borrow-trend')
    return response.data
  } catch (error) {
    console.error('获取预测数据失败')
    return {
      historical: [
        { date: '2024-07', actual: 320, predicted: 320 },
        { date: '2024-08', actual: 280, predicted: 280 },
        { date: '2024-09', actual: 450, predicted: 450 },
        { date: '2024-10', actual: 520, predicted: 520 },
        { date: '2024-11', actual: 480, predicted: 480 },
        { date: '2024-12', actual: 510, predicted: 510 },
      ],
      forecast: [
        { date: '2025-01', actual: null, predicted: 380 },
        { date: '2025-02', actual: null, predicted: 350 },
        { date: '2025-03', actual: null, predicted: 520 },
      ],
      trend: '平稳',
      confidence: 0.75
    }
  }
}

// 获取分类预测
export async function fetchCategoryPrediction() {
  try {
    const response = await api.get('/prediction/popular-categories')
    return response.data
  } catch (error) {
    console.error('获取分类预测失败')
    return {
      predictions: [
        { category: '计算机', current: 2850, predicted: 3135, growth_rate: 10 },
        { category: '经济管理', current: 1890, predicted: 2079, growth_rate: 10 },
        { category: '文学', current: 2120, predicted: 2014, growth_rate: -5 },
        { category: '数学', current: 1560, predicted: 1482, growth_rate: -5 },
        { category: '外语', current: 1340, predicted: 1273, growth_rate: -5 },
      ],
      recommendation: '建议增加计算机类和经济管理类图书采购',
      borrow_stats: { total_borrows: 0, books_with_history: 0, years_covered: 0 }
    }
  }
}

// 获取读者类型分析
export async function fetchReaderAnalysis() {
  try {
    const response = await api.get('/prediction/reader-analysis')
    return response.data
  } catch (error) {
    console.error('获取读者分析失败')
    return {
      distribution: [],
      total_borrows: 0,
      message: '暂无数据'
    }
  }
}
