import ReactECharts from 'echarts-for-react'
import { CategoryData } from '../../types'

interface PieChartProps {
  data: CategoryData[]
}

function PieChart({ data }: PieChartProps) {
  const option = {
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)',
      backgroundColor: '#fff',
      borderColor: '#ddd',
      textStyle: { color: '#333' }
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
      center: ['35%', '50%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderRadius: 10,
        borderColor: '#fff',
        borderWidth: 2
      },
      label: { show: false },
      emphasis: {
        label: {
          show: true,
          fontSize: 16,
          fontWeight: 'bold',
          color: '#333'
        }
      },
      labelLine: { show: false },
      data: data.map((d, i) => ({
        value: d.count,
        name: d.category,
        itemStyle: {
          color: [
            '#3498db', '#2ecc71', '#e74c3c', '#f39c12',
            '#9b59b6', '#1abc9c', '#e67e22', '#34495e'
          ][i % 8]
        }
      }))
    }]
  }

  return <ReactECharts option={option} style={{ height: '280px' }} />
}

export default PieChart

