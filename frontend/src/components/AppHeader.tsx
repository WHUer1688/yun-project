import { Layout, Menu, Button } from 'antd'
import { HomeOutlined, PlusOutlined } from '@ant-design/icons'
import { useNavigate, useLocation } from 'react-router-dom'

const { Header } = Layout

const AppHeader = () => {
  const navigate = useNavigate()
  const location = useLocation()

  const menuItems = [
    {
      key: '/',
      icon: <HomeOutlined />,
      label: '首页',
    },
  ]

  return (
    <Header style={{ position: 'fixed', zIndex: 1, width: '100%', display: 'flex', alignItems: 'center' }}>
      <div style={{ color: '#fff', fontSize: '20px', fontWeight: 'bold', marginRight: '20px' }}>
        博客系统
      </div>
      <Menu
        theme="dark"
        mode="horizontal"
        selectedKeys={[location.pathname]}
        items={menuItems}
        style={{ flex: 1, minWidth: 0 }}
        onClick={({ key }) => navigate(key)}
      />
      <Button
        type="primary"
        icon={<PlusOutlined />}
        onClick={() => navigate('/article/new')}
        style={{ marginLeft: 'auto' }}
      >
        写文章
      </Button>
    </Header>
  )
}

export default AppHeader



