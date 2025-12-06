import { useState, useEffect } from 'react'
import { List, Card, Button, Pagination, Tag, message, Popconfirm, Space } from 'antd'
import { EditOutlined, DeleteOutlined, EyeOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import { articleService, Article } from '../services/api'

const ArticleList = () => {
  const [articles, setArticles] = useState<Article[]>([])
  const [loading, setLoading] = useState(false)
  const [currentPage, setCurrentPage] = useState(1)
  const [totalPages, setTotalPages] = useState(0)
  const [totalItems, setTotalItems] = useState(0)
  const pageSize = 10
  const navigate = useNavigate()

  const loadArticles = async (page: number) => {
    setLoading(true)
    try {
      const response = await articleService.getArticles(page - 1, pageSize)
      setArticles(response.articles)
      setCurrentPage(response.currentPage + 1)
      setTotalPages(response.totalPages)
      setTotalItems(response.totalItems)
    } catch (error) {
      message.error('加载文章列表失败')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadArticles(1)
  }, [])

  const handleDelete = async (id: number) => {
    try {
      await articleService.deleteArticle(id)
      message.success('删除成功')
      loadArticles(currentPage)
    } catch (error) {
      message.error('删除失败')
      console.error(error)
    }
  }

  const formatDate = (dateString?: string) => {
    if (!dateString) return ''
    return new Date(dateString).toLocaleString('zh-CN')
  }

  return (
    <div>
      <h1 style={{ marginBottom: 24 }}>文章列表</h1>
      <List
        loading={loading}
        dataSource={articles}
        renderItem={(article) => (
          <List.Item>
            <Card
              style={{ width: '100%' }}
              actions={[
                <Button
                  type="link"
                  icon={<EyeOutlined />}
                  onClick={() => navigate(`/article/${article.id}`)}
                >
                  查看
                </Button>,
                <Button
                  type="link"
                  icon={<EditOutlined />}
                  onClick={() => navigate(`/article/edit/${article.id}`)}
                >
                  编辑
                </Button>,
                <Popconfirm
                  title="确定要删除这篇文章吗？"
                  onConfirm={() => article.id && handleDelete(article.id)}
                  okText="确定"
                  cancelText="取消"
                >
                  <Button type="link" danger icon={<DeleteOutlined />}>
                    删除
                  </Button>
                </Popconfirm>,
              ]}
            >
              <Card.Meta
                title={
                  <Space>
                    <span>{article.title}</span>
                    {article.category && <Tag color="blue">{article.category}</Tag>}
                  </Space>
                }
                description={
                  <div>
                    <div style={{ marginBottom: 8 }}>
                      {article.content.length > 150
                        ? article.content.substring(0, 150) + '...'
                        : article.content}
                    </div>
                    <div style={{ fontSize: 12, color: '#999' }}>
                      {article.author && <span>作者: {article.author} </span>}
                      <span>创建时间: {formatDate(article.createdAt)}</span>
                    </div>
                  </div>
                }
              />
            </Card>
          </List.Item>
        )}
      />
      {totalPages > 1 && (
        <div style={{ textAlign: 'center', marginTop: 24 }}>
          <Pagination
            current={currentPage}
            total={totalItems}
            pageSize={pageSize}
            onChange={loadArticles}
            showTotal={(total) => `共 ${total} 条`}
          />
        </div>
      )}
    </div>
  )
}

export default ArticleList



