import ReactECharts from 'echarts-for-react'
import { BookRank } from '../../types'

interface BarChartProps {
  data: BookRank[]
}

function BarChart({ data }: BarChartProps) {
  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      backgroundColor: '#fff',
      borderColor: '#ddd',
      textStyle: { color: '#333' }
    },
    grid: {
      left: '3%',
      right: '10%',
      bottom: '3%',
      top: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'value',
      axisLine: { lineStyle: { color: '#ddd' } },
      axisLabel: { color: '#666' },
      splitLine: { lineStyle: { color: '#eee' } }
    },
    yAxis: {
      type: 'category',
      data: data.map(d => d.title.length > 10 ? d.title.slice(0, 10) + '...' : d.title).reverse(),
      axisLine: { lineStyle: { color: '#ddd' } },
      axisLabel: { color: '#666', fontSize: 11 }
    },
    series: [{
      data: data.map(d => d.borrowCount).reverse(),
      type: 'bar',
      barWidth: '60%',
      itemStyle: {
        color: {
          type: 'linear',
          x: 0, y: 0, x2: 1, y2: 0,
          colorStops: [
            { offset: 0, color: '#2ecc71' },
            { offset: 1, color: '#3498db' }
          ]
        },
        borderRadius: [0, 4, 4, 0]
      },
      label: {
        show: true,
        position: 'right',
        color: '#666'
      }
    }]
  }

  return <ReactECharts option={option} style={{ height: '250px' }} />
}

export default BarChart

