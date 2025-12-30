import { useState, useEffect } from 'react'
import StatCard from './StatCard'
import LineChart from './charts/LineChart'
import BarChart from './charts/BarChart'
import PieChart from './charts/PieChart'
import WordCloudChart from './charts/WordCloudChart'
import GaugeChart from './charts/GaugeChart'
import { DashboardData } from '../types'
import { fetchDashboardData } from '../api'
import './Dashboard.css'

function Dashboard() {
  const [data, setData] = useState<DashboardData | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const result = await fetchDashboardData()
      setData(result)
    } catch (error) {
      console.error('加载数据失败:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="loading">📚 数据加载中...</div>
  }

  if (!data) {
    return <div className="error">❌ 数据加载失败</div>
  }

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <h1>📚 图书馆数据分析大屏</h1>
        <span className="update-time">更新时间: {new Date().toLocaleString()}</span>
      </header>

      <div className="dashboard-content">
        {/* 第一行：统计卡片 + 趋势图 + TOP10 */}
        <div className="row row-1">
          <div className="stat-cards">
            <StatCard title="馆藏总量" value={data.stats.totalBooks} icon="📖" color="#3498db" />
            <StatCard title="在借数量" value={data.stats.borrowedCount} icon="📤" color="#e74c3c" />
            <StatCard title="在架数量" value={data.stats.availableCount} icon="📥" color="#2ecc71" />
          </div>
          <div className="chart-container trend-chart">
            <h3>📈 借阅趋势</h3>
            <LineChart data={data.borrowTrend} />
          </div>
          <div className="chart-container top-books">
            <h3>🏆 TOP10热门图书</h3>
            <BarChart data={data.topBooks} />
          </div>
        </div>

        {/* 第二行：学科分布 + 词云 + 利用率 */}
        <div className="row row-2">
          <div className="chart-container category-pie">
            <h3>📊 学科分布</h3>
            <PieChart data={data.categoryDistribution} />
          </div>
          <div className="chart-container word-cloud">
            <h3>☁️ 热门关键词</h3>
            <WordCloudChart data={data.keywords} />
          </div>
          <div className="chart-container utilization">
            <h3>📊 馆藏利用率</h3>
            <GaugeChart value={data.stats.utilizationRate} />
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard

