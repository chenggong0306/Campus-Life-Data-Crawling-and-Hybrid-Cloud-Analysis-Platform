import './StatCard.css'

interface StatCardProps {
  title: string
  value: number
  icon: string
  color: string
}

function StatCard({ title, value, icon, color }: StatCardProps) {
  return (
    <div className="stat-card" style={{ borderLeftColor: color }}>
      <div className="stat-icon">{icon}</div>
      <div className="stat-info">
        <span className="stat-value" style={{ color }}>{value.toLocaleString()}</span>
        <span className="stat-title">{title}</span>
      </div>
    </div>
  )
}

export default StatCard

