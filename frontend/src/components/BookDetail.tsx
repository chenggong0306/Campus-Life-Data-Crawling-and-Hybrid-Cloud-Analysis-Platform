import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import { fetchBookDetail } from '../api'
import './BookDetail.css'

interface Holding {
  barcode: string
  call_number: string
  location: string
  loan_type: string
  status: string
  due_date: string | null
}

interface BookDetailData {
  book_id: string
  title: string
  author: string | null
  publisher: string | null
  publish_year: string | null
  isbn: string | null
  call_number: string | null
  category: string | null
  summary: string | null
  holdings: Holding[]
}

function BookDetail() {
  const { bookId } = useParams<{ bookId: string }>()
  const [book, setBook] = useState<BookDetailData | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (bookId) {
      loadBook(bookId)
    }
  }, [bookId])

  const loadBook = async (id: string) => {
    setLoading(true)
    try {
      const result = await fetchBookDetail(id)
      setBook(result)
    } catch (error) {
      console.error('加载失败:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) return <div className="loading">加载中...</div>
  if (!book) return <div className="error">图书不存在</div>

  return (
    <div className="book-detail-page">
      <Link to="/books" className="back-link">← 返回列表</Link>
      
      <div className="book-info-card">
        <h1>{book.title}</h1>
        
        <div className="info-grid">
          <div className="info-item">
            <label>作者</label>
            <span>{book.author || '-'}</span>
          </div>
          <div className="info-item">
            <label>出版社</label>
            <span>{book.publisher || '-'}</span>
          </div>
          <div className="info-item">
            <label>出版年</label>
            <span>{book.publish_year || '-'}</span>
          </div>
          <div className="info-item">
            <label>ISBN</label>
            <span>{book.isbn || '-'}</span>
          </div>
          <div className="info-item">
            <label>索书号</label>
            <span>{book.call_number || '-'}</span>
          </div>
          <div className="info-item">
            <label>分类</label>
            <span>{book.category || '-'}</span>
          </div>
        </div>

        {book.summary && (
          <div className="summary">
            <h3>📝 内容简介</h3>
            <p>{book.summary}</p>
          </div>
        )}
      </div>

      <div className="holdings-section">
        <h2>📦 馆藏信息 ({book.holdings.length}册)</h2>
        <table className="holdings-table">
          <thead>
            <tr>
              <th>条码</th>
              <th>索书号</th>
              <th>馆藏地</th>
              <th>流通类型</th>
              <th>状态</th>
              <th>应还日期</th>
            </tr>
          </thead>
          <tbody>
            {book.holdings.map((h, i) => (
              <tr key={i}>
                <td>{h.barcode || '-'}</td>
                <td>{h.call_number || '-'}</td>
                <td>{h.location || '-'}</td>
                <td>{h.loan_type || '-'}</td>
                <td className={h.status?.includes('借出') ? 'status-out' : 'status-in'}>
                  {h.status || '-'}
                </td>
                <td>{h.due_date || '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

export default BookDetail

