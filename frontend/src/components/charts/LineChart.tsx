import ReactECharts from 'echarts-for-react'
import { TrendData } from '../../types'

interface LineChartProps {
  data: TrendData[]
}

function LineChart({ data }: LineChartProps) {
  const option = {
    tooltip: {
      trigger: 'axis',
      backgroundColor: '#fff',
      borderColor: '#ddd',
      textStyle: { color: '#333' }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      top: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(d => d.date),
      axisLine: { lineStyle: { color: '#ddd' } },
      axisLabel: { color: '#666' }
    },
    yAxis: {
      type: 'value',
      axisLine: { lineStyle: { color: '#ddd' } },
      axisLabel: { color: '#666' },
      splitLine: { lineStyle: { color: '#eee' } }
    },
    series: [{
      data: data.map(d => d.count),
      type: 'line',
      smooth: true,
      symbol: 'circle',
      symbolSize: 8,
      lineStyle: { color: '#3498db', width: 3 },
      itemStyle: { color: '#3498db' },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0, y: 0, x2: 0, y2: 1,
          colorStops: [
            { offset: 0, color: 'rgba(52,152,219,0.3)' },
            { offset: 1, color: 'rgba(52,152,219,0)' }
          ]
        }
      }
    }]
  }

  return <ReactECharts option={option} style={{ height: '250px' }} />
}

export default LineChart

