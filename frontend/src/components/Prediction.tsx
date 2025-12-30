import { useState, useEffect } from 'react'
import ReactECharts from 'echarts-for-react'
import { fetchBorrowPrediction, fetchCategoryPrediction, fetchReaderAnalysis } from '../api'
import './Prediction.css'

interface PredictionPoint {
  date: string
  actual: number | null
  predicted: number
  lower_bound?: number
  upper_bound?: number
}

interface BorrowPrediction {
  historical: PredictionPoint[]
  forecast: PredictionPoint[]
  trend: string
  confidence: number
  method: string
  data_source: string
}

interface CategoryPrediction {
  predictions: Array<{
    category: string
    current: number
    predicted: number
    growth_rate: number
  }>
  recommendation: string
  borrow_stats?: {
    total_borrows: number
    books_with_history: number
    years_covered: number
  }
}

interface ReaderAnalysis {
  distribution: Array<{
    reader_type: string
    count: number
    percentage: number
  }>
  total_borrows: number
  message: string
}

function Prediction() {
  const [borrowData, setBorrowData] = useState<BorrowPrediction | null>(null)
  const [categoryData, setCategoryData] = useState<CategoryPrediction | null>(null)
  const [readerData, setReaderData] = useState<ReaderAnalysis | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [borrow, category, reader] = await Promise.all([
        fetchBorrowPrediction(),
        fetchCategoryPrediction(),
        fetchReaderAnalysis()
      ])
      setBorrowData(borrow)
      setCategoryData(category)
      setReaderData(reader)
    } catch (error) {
      console.error('加载预测数据失败:', error)
    } finally {
      setLoading(false)
    }
  }

  const getTrendChartOption = () => {
    if (!borrowData) return {}

    const allData = [...borrowData.historical, ...borrowData.forecast]
    const dates = allData.map(d => d.date)
    const actualData = allData.map(d => d.actual)
    const predictedData = allData.map(d => d.predicted)

    // 置信区间数据
    const lowerBound = allData.map(d => d.lower_bound ?? d.predicted)
    const upperBound = allData.map(d => d.upper_bound ?? d.predicted)

    return {
      tooltip: {
        trigger: 'axis',
        backgroundColor: '#fff',
        borderColor: '#ddd',
        textStyle: { color: '#333' },
        formatter: (params: any) => {
          let result = `<strong>${params[0].axisValue}</strong><br/>`
          params.forEach((p: any) => {
            if (p.value !== null && p.value !== undefined) {
              result += `${p.marker} ${p.seriesName}: ${p.value}<br/>`
            }
          })
          return result
        }
      },
      legend: { data: ['实际值', '预测值', '置信区间'], textStyle: { color: '#666' } },
      grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
      xAxis: {
        type: 'category',
        data: dates,
        axisLabel: { color: '#666' },
        axisLine: { lineStyle: { color: '#ddd' } }
      },
      yAxis: {
        type: 'value',
        axisLabel: { color: '#666' },
        splitLine: { lineStyle: { color: '#eee' } }
      },
      series: [
        {
          name: '实际值',
          type: 'line',
          data: actualData,
          itemStyle: { color: '#3498db' },
          lineStyle: { width: 3 },
          symbol: 'circle',
          symbolSize: 8
        },
        {
          name: '预测值',
          type: 'line',
          data: predictedData,
          itemStyle: { color: '#e74c3c' },
          lineStyle: { type: 'dashed', width: 2 },
          symbol: 'diamond',
          symbolSize: 8
        },
        {
          name: '置信区间',
          type: 'line',
          data: upperBound,
          lineStyle: { opacity: 0 },
          areaStyle: { color: 'rgba(231, 76, 60, 0.1)' },
          stack: 'confidence',
          symbol: 'none'
        },
        {
          name: '置信下界',
          type: 'line',
          data: lowerBound,
          lineStyle: { opacity: 0 },
          areaStyle: { color: '#fff' },
          stack: 'confidence',
          symbol: 'none'
        }
      ]
    }
  }

  const getReaderPieOption = () => {
    if (!readerData || !readerData.distribution.length) return {}

    return {
      tooltip: {
        trigger: 'item',
        formatter: '{b}: {c} ({d}%)'
      },
      legend: {
        orient: 'vertical',
        right: '5%',
        top: 'center',
        textStyle: { color: '#666' }
      },
      series: [{
        type: 'pie',
        radius: ['40%', '70%'],
        center: ['40%', '50%'],
        avoidLabelOverlap: false,
        itemStyle: {
          borderRadius: 10,
          borderColor: '#fff',
          borderWidth: 2
        },
        label: {
          show: false,
          position: 'center'
        },
        emphasis: {
          label: {
            show: true,
            fontSize: 20,
            fontWeight: 'bold'
          }
        },
        labelLine: { show: false },
        data: readerData.distribution.map((r, i) => ({
          value: r.count,
          name: r.reader_type,
          itemStyle: {
            color: ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#1abc9c'][i % 6]
          }
        }))
      }]
    }
  }

  if (loading) return <div className="loading">加载中...</div>

  return (
    <div className="prediction-page">
      <h1>📈 借阅趋势预测</h1>

      <div className="prediction-cards">
        <div className="pred-card">
          <h3>趋势方向</h3>
          <span className={`trend-value trend-${borrowData?.trend}`}>
            {borrowData?.trend === '上升' ? '📈' : borrowData?.trend === '下降' ? '📉' : '➡️'}
            {borrowData?.trend}
          </span>
        </div>
        <div className="pred-card">
          <h3>预测置信度</h3>
          <span className="confidence-value">{((borrowData?.confidence || 0) * 100).toFixed(0)}%</span>
        </div>
        <div className="pred-card">
          <h3>预测方法</h3>
          <span className="method-value">{borrowData?.method || '线性回归'}</span>
        </div>
        <div className="pred-card">
          <h3>数据来源</h3>
          <span className="source-value">{borrowData?.data_source || '模拟数据'}</span>
        </div>
      </div>

      {categoryData?.borrow_stats && categoryData.borrow_stats.total_borrows > 0 && (
        <div className="stats-banner">
          <div className="stat-item">
            <span className="stat-number">{categoryData.borrow_stats.total_borrows.toLocaleString()}</span>
            <span className="stat-label">历史总借阅次数</span>
          </div>
          <div className="stat-item">
            <span className="stat-number">{categoryData.borrow_stats.books_with_history}</span>
            <span className="stat-label">有借阅记录的图书</span>
          </div>
          <div className="stat-item">
            <span className="stat-number">{categoryData.borrow_stats.years_covered}</span>
            <span className="stat-label">数据覆盖年份</span>
          </div>
        </div>
      )}

      <div className="chart-section">
        <h2>借阅量趋势预测</h2>
        <p className="chart-desc">实线为历史数据，虚线为预测值，阴影区域为95%置信区间</p>
        <ReactECharts option={getTrendChartOption()} style={{ height: '350px' }} />
      </div>

      <div className="two-column">
        <div className="category-section">
          <h2>📊 分类热度预测</h2>
          {categoryData && (
            <>
              <table className="category-table">
                <thead>
                  <tr><th>分类</th><th>当前</th><th>预测</th><th>增长率</th></tr>
                </thead>
                <tbody>
                  {categoryData.predictions.map(p => (
                    <tr key={p.category}>
                      <td>{p.category}</td>
                      <td>{p.current}</td>
                      <td>{p.predicted}</td>
                      <td className={p.growth_rate > 0 ? 'positive' : 'negative'}>
                        {p.growth_rate > 0 ? '+' : ''}{p.growth_rate}%
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <div className="recommendation">💡 {categoryData.recommendation}</div>
            </>
          )}
        </div>

        <div className="reader-section">
          <h2>👥 读者类型分布</h2>
          {readerData && readerData.distribution.length > 0 ? (
            <>
              <ReactECharts option={getReaderPieOption()} style={{ height: '280px' }} />
              <p className="reader-info">{readerData.message}</p>
            </>
          ) : (
            <div className="no-data">
              <p>暂无读者类型数据</p>
              <p className="hint">运行爬虫获取真实借阅数据后将显示读者分布</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default Prediction

