import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './components/Dashboard'
import BookList from './components/BookList'
import BookDetail from './components/BookDetail'
import Prediction from './components/Prediction'

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="books" element={<BookList />} />
          <Route path="books/:bookId" element={<BookDetail />} />
          <Route path="prediction" element={<Prediction />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App

