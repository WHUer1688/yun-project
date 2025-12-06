import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { Layout } from 'antd'
import AppHeader from './components/AppHeader'
import ArticleList from './pages/ArticleList'
import ArticleDetail from './pages/ArticleDetail'
import ArticleForm from './pages/ArticleForm'
import './App.css'

const { Content, Footer } = Layout

function App() {
  return (
    <Router>
      <Layout className="layout">
        <AppHeader />
        <Content style={{ padding: '0 50px', marginTop: 64, minHeight: 'calc(100vh - 64px)' }}>
          <div style={{ background: '#fff', padding: 24, minHeight: 380 }}>
            <Routes>
              <Route path="/" element={<ArticleList />} />
              <Route path="/article/:id" element={<ArticleDetail />} />
              <Route path="/article/new" element={<ArticleForm />} />
              <Route path="/article/edit/:id" element={<ArticleForm />} />
            </Routes>
          </div>
        </Content>
        <Footer style={{ textAlign: 'center' }}>
          博客系统 ©2024 基于云平台高可用部署
        </Footer>
      </Layout>
    </Router>
  )
}

export default App



