import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Form, Input, Button, message, Card } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import { articleService, Article } from '../services/api'

const { TextArea } = Input

const ArticleForm = () => {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)
  const [initialLoading, setInitialLoading] = useState(!!id)

  useEffect(() => {
    if (id) {
      const loadArticle = async () => {
        try {
          const article = await articleService.getArticle(Number(id))
          form.setFieldsValue(article)
        } catch (error) {
          message.error('加载文章失败')
          console.error(error)
        } finally {
          setInitialLoading(false)
        }
      }
      loadArticle()
    } else {
      setInitialLoading(false)
    }
  }, [id, form])

  const handleSubmit = async (values: Partial<Article>) => {
    setLoading(true)
    try {
      if (id) {
        await articleService.updateArticle(Number(id), values)
        message.success('更新成功')
      } else {
        await articleService.createArticle(values as Omit<Article, 'id'>)
        message.success('创建成功')
      }
      navigate('/')
    } catch (error) {
      message.error(id ? '更新失败' : '创建失败')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  if (initialLoading) {
    return <div>加载中...</div>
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
      <Card title={id ? '编辑文章' : '创建文章'}>
        <Form
          form={form}
          layout="vertical"
          onFinish={handleSubmit}
          initialValues={{
            author: '匿名',
            category: '未分类',
          }}
        >
          <Form.Item
            name="title"
            label="标题"
            rules={[{ required: true, message: '请输入标题' }]}
          >
            <Input placeholder="请输入文章标题" maxLength={200} />
          </Form.Item>

          <Form.Item
            name="content"
            label="内容"
            rules={[{ required: true, message: '请输入文章内容' }]}
          >
            <TextArea
              rows={15}
              placeholder="请输入文章内容"
              showCount
            />
          </Form.Item>

          <Form.Item name="author" label="作者">
            <Input placeholder="请输入作者名称" maxLength={50} />
          </Form.Item>

          <Form.Item name="category" label="分类">
            <Input placeholder="请输入分类" maxLength={50} />
          </Form.Item>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading} block>
              {id ? '更新' : '创建'}
            </Button>
          </Form.Item>
        </Form>
      </Card>
    </div>
  )
}

export default ArticleForm



