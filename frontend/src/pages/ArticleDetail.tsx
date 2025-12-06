import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Card, Button, Tag, Spin, message } from 'antd'
import { ArrowLeftOutlined, EditOutlined } from '@ant-design/icons'
import { articleService, Article } from '../services/api'

const ArticleDetail = () => {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const [article, setArticle] = useState<Article | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const loadArticle = async () => {
      if (!id) return
      setLoading(true)
      try {
        const data = await articleService.getArticle(Number(id))
        setArticle(data)
      } catch (error) {
        message.error('加载文章失败')
        console.error(error)
      } finally {
        setLoading(false)
      }
    }
    loadArticle()
  }, [id])

  const formatDate = (dateString?: string) => {
    if (!dateString) return ''
    return new Date(dateString).toLocaleString('zh-CN')
  }

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: 50 }}>
        <Spin size="large" />
      </div>
    )
  }

  if (!article) {
    return <div>文章不存在</div>
  }

  return (
    <div>
      <Button
        icon={<ArrowLeftOutlined />}
        onClick={() => navigate('/')}
        style={{ marginBottom: 16 }}
      >
        返回列表
      </Button>
      <Card
        title={
          <div>
            <h1 style={{ margin: 0 }}>{article.title}</h1>
            <div style={{ marginTop: 16, fontSize: 14, color: '#666' }}>
              {article.category && (
                <Tag color="blue" style={{ marginRight: 8 }}>
                  {article.category}
                </Tag>
              )}
              {article.author && <span>作者: {article.author} </span>}
              <span>创建时间: {formatDate(article.createdAt)}</span>
              {article.updatedAt && article.updatedAt !== article.createdAt && (
                <span style={{ marginLeft: 16 }}>
                  更新时间: {formatDate(article.updatedAt)}
                </span>
              )}
            </div>
          </div>
        }
        extra={
          <Button
            type="primary"
            icon={<EditOutlined />}
            onClick={() => navigate(`/article/edit/${article.id}`)}
          >
            编辑
          </Button>
        }
      >
        <div
          style={{
            whiteSpace: 'pre-wrap',
            lineHeight: 1.8,
            fontSize: 16,
            minHeight: 200,
          }}
        >
          {article.content}
        </div>
      </Card>
    </div>
  )
}

export default ArticleDetail



