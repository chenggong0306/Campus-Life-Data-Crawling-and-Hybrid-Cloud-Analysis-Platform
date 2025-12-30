import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { fetchBooks, exportBooksCSV } from '../api'
import './BookList.css'

interface Book {
  book_id: string
  title: string
  author: string | null
  publisher: string | null
  publish_year: string | null
  category: string | null
}

interface BookListData {
  total: number
  page: number
  page_size: number
  total_pages: number
  items: Book[]
}

function BookList() {
  const [data, setData] = useState<BookListData | null>(null)
  const [loading, setLoading] = useState(true)
  const [search, setSearch] = useState('')
  const [searchInput, setSearchInput] = useState('')
  const [page, setPage] = useState(1)

  useEffect(() => {
    loadBooks()
  }, [page, search])

  const loadBooks = async () => {
    setLoading(true)
    try {
      const result = await fetchBooks(page, 20, search || undefined)
      setData(result)
    } catch (error) {
      console.error('加载失败:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleSearch = () => {
    setPage(1)
    setSearch(searchInput)
  }

  const handleExport = async () => {
    try {
      await exportBooksCSV(search || undefined)
    } catch (error) {
      console.error('导出失败:', error)
    }
  }

  return (
    <div className="book-list-page">
      <header className="page-header">
        <h1>📚 图书列表</h1>
        <div className="header-actions">
          <div className="search-box">
            <input
              type="text"
              placeholder="搜索书名/作者..."
              value={searchInput}
              onChange={e => setSearchInput(e.target.value)}
              onKeyDown={e => e.key === 'Enter' && handleSearch()}
            />
            <button onClick={handleSearch}>🔍 搜索</button>
          </div>
          <button className="export-btn" onClick={handleExport}>📥 导出CSV</button>
        </div>
      </header>

      {loading ? (
        <div className="loading">加载中...</div>
      ) : data ? (
        <>
          <div className="stats-bar">
            共 <strong>{data.total}</strong> 本图书
            {search && <span>（搜索: {search}）</span>}
          </div>

          <table className="book-table">
            <thead>
              <tr>
                <th>书名</th>
                <th>作者</th>
                <th>出版社</th>
                <th>出版年</th>
                <th>分类</th>
                <th>操作</th>
              </tr>
            </thead>
            <tbody>
              {data.items.map(book => (
                <tr key={book.book_id}>
                  <td className="title-cell">
                    <Link to={`/books/${book.book_id}`}>{book.title}</Link>
                  </td>
                  <td>{book.author || '-'}</td>
                  <td>{book.publisher || '-'}</td>
                  <td>{book.publish_year || '-'}</td>
                  <td>{book.category || '-'}</td>
                  <td>
                    <Link to={`/books/${book.book_id}`} className="detail-link">查看详情</Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          <div className="pagination">
            <button disabled={page <= 1} onClick={() => setPage(p => p - 1)}>上一页</button>
            <span>第 {page} / {data.total_pages} 页</span>
            <button disabled={page >= data.total_pages} onClick={() => setPage(p => p + 1)}>下一页</button>
          </div>
        </>
      ) : (
        <div className="error">加载失败</div>
      )}
    </div>
  )
}

export default BookList

