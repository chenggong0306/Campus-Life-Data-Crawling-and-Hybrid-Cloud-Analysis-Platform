import ReactECharts from 'echarts-for-react'
import 'echarts-wordcloud'
import { KeywordData } from '../../types'

interface WordCloudChartProps {
  data: KeywordData[]
}

function WordCloudChart({ data }: WordCloudChartProps) {
  const option = {
    tooltip: {
      show: true,
      backgroundColor: 'rgba(0, 0, 0, 0.7)',
      textStyle: { color: '#fff' }
    },
    series: [{
      type: 'wordCloud',
      shape: 'circle',
      left: 'center',
      top: 'center',
      width: '90%',
      height: '90%',
      sizeRange: [14, 50],
      rotationRange: [-45, 45],
      rotationStep: 15,
      gridSize: 8,
      drawOutOfBound: false,
      textStyle: {
        fontFamily: 'sans-serif',
        fontWeight: 'bold',
        color: function () {
          const colors = ['#00d4ff', '#00ff88', '#ff6b6b', '#ffd93d', '#6bcfff', '#95e1d3']
          return colors[Math.floor(Math.random() * colors.length)]
        }
      },
      emphasis: {
        textStyle: {
          shadowBlur: 10,
          shadowColor: '#333'
        }
      },
      data: data.map(d => ({
        name: d.word,
        value: d.count
      }))
    }]
  }

  return <ReactECharts option={option} style={{ height: '280px' }} />
}

export default WordCloudChart

