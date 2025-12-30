import ReactECharts from 'echarts-for-react'

interface GaugeChartProps {
  value: number
}

function GaugeChart({ value }: GaugeChartProps) {
  const option = {
    series: [{
      type: 'gauge',
      startAngle: 200,
      endAngle: -20,
      center: ['50%', '60%'],
      radius: '90%',
      min: 0,
      max: 100,
      splitNumber: 10,
      axisLine: {
        lineStyle: {
          width: 20,
          color: [
            [0.3, '#e74c3c'],
            [0.7, '#f39c12'],
            [1, '#2ecc71']
          ]
        }
      },
      pointer: {
        itemStyle: { color: 'auto' },
        width: 5
      },
      axisTick: {
        distance: -25,
        length: 8,
        lineStyle: { color: '#fff', width: 2 }
      },
      splitLine: {
        distance: -30,
        length: 20,
        lineStyle: { color: '#fff', width: 3 }
      },
      axisLabel: {
        color: 'rgba(255,255,255,0.7)',
        distance: 35,
        fontSize: 12
      },
      detail: {
        valueAnimation: true,
        formatter: '{value}%',
        color: '#fff',
        fontSize: 24,
        offsetCenter: [0, '40%']
      },
      data: [{ value: Math.round(value) }]
    }]
  }

  return <ReactECharts option={option} style={{ height: '280px' }} />
}

export default GaugeChart

