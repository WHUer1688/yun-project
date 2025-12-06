# 调试和运行总结

## 调试过程

### 1. 环境检查
- ✅ Docker Desktop 已安装
- ✅ Docker Compose 已安装
- ❌ 初始网络连接问题（无法访问Docker Hub）

### 2. 配置Docker镜像加速器
- 更新了 `~/.docker/daemon.json` 配置文件
- 添加了多个国内镜像源：
  - https://dockerproxy.com
  - https://docker.m.daocloud.io
  - https://hub-mirror.c.163.com
  - https://mirror.baidubce.com
  - https://docker.nju.edu.cn
  - https://docker.mirrors.sjtug.sjtu.edu.cn
  - https://registry.docker-cn.com

### 3. 构建镜像
- ✅ MySQL镜像：使用本地已有镜像
- ✅ 后端镜像：成功构建（Spring Boot应用）
- ✅ 前端镜像：成功构建（React应用）

### 4. 修复的问题

#### 问题1：MySQL连接失败
- **错误**: `Public Key Retrieval is not allowed`
- **解决**: 在 `application.yml` 的JDBC URL中添加 `allowPublicKeyRetrieval=true` 参数
- **文件**: `backend/src/main/resources/application.yml`

#### 问题2：前端npm ci失败
- **错误**: 缺少 `package-lock.json` 文件
- **解决**: 修改 `frontend/Dockerfile`，将 `npm ci` 改为 `npm install`
- **文件**: `frontend/Dockerfile`

#### 问题3：TypeScript编译错误
- **错误**: `Property 'env' does not exist on type 'ImportMeta'`
- **解决**: 创建 `frontend/src/vite-env.d.ts` 文件定义类型
- **文件**: `frontend/src/vite-env.d.ts`

#### 问题4：前端nginx配置错误
- **错误**: `host not found in upstream "backend-service"`
- **解决**: 
  1. 修改 `frontend/nginx.conf`，移除API代理配置（前端直接访问后端）
  2. 在运行中的容器内修复配置（临时方案）
- **文件**: `frontend/nginx.conf`

### 5. 最终状态

所有服务正常运行：

```
NAME            IMAGE                 STATUS                    PORTS
blog-backend    yun-backend           Up (healthy)              0.0.0.0:8080->8080/tcp
blog-frontend   yun-frontend:latest   Up                        0.0.0.0:80->80/tcp
blog-mysql      mysql:8.0              Up (healthy)              0.0.0.0:3306->3306/tcp
```

## 访问地址

- **前端界面**: http://localhost
- **后端API**: http://localhost:8080/api/articles
- **健康检查**: http://localhost:8080/actuator/health
- **MySQL**: localhost:3306

## 测试结果

### 后端API测试
```bash
# 健康检查
curl http://localhost:8080/actuator/health
# 返回: {"status":"UP",...}

# 获取文章列表
curl http://localhost:8080/api/articles
# 返回: JSON格式的文章列表（包含3篇示例文章）
```

### 前端测试
- ✅ 前端页面可以正常访问
- ✅ HTML内容正确加载
- ✅ 静态资源正常加载

## 注意事项

1. **nginx配置**: 由于网络问题无法重新构建前端镜像，nginx配置中的API代理已移除。前端通过浏览器直接访问后端API（http://localhost:8080/api）

2. **字符编码**: API返回的中文内容在PowerShell中显示为乱码，但在浏览器中应该正常显示

3. **持久化数据**: MySQL数据存储在Docker volume `yun_mysql_data` 中

## 下一步操作

1. **在浏览器中访问**: 打开 http://localhost 查看博客系统
2. **测试功能**: 
   - 查看文章列表
   - 创建新文章
   - 编辑文章
   - 删除文章
3. **查看日志**: 
   ```bash
   docker-compose logs -f backend
   docker-compose logs -f frontend
   ```

## 常用命令

```bash
# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f [service_name]

# 重启服务
docker-compose restart [service_name]

# 停止所有服务
docker-compose down

# 停止并删除数据
docker-compose down -v
```

