import { Outlet, Link, useLocation } from 'react-router-dom'
import './Layout.css'

function Layout() {
  const location = useLocation()
  
  const navItems = [
    { path: '/', label: '📊 数据大屏', icon: '📊' },
    { path: '/books', label: '📚 图书列表', icon: '📚' },
    { path: '/prediction', label: '📈 借阅预测', icon: '📈' },
  ]

  return (
    <div className="layout">
      <nav className="sidebar">
        <div className="logo">
          <span>📚</span>
          <h2>图书馆分析平台</h2>
        </div>
        <ul className="nav-list">
          {navItems.map(item => (
            <li key={item.path}>
              <Link 
                to={item.path} 
                className={location.pathname === item.path ? 'active' : ''}
              >
                {item.label}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
      <main className="main-content">
        <Outlet />
      </main>
    </div>
  )
}

export default Layout

