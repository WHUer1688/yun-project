# 快速使用指南

## 方式一：Docker Compose 一键启动（最简单）

这是最快的方式，适合本地开发和测试。

### 1. 启动所有服务

```bash
# 在项目根目录执行
docker-compose up -d
```

这个命令会启动：
- MySQL数据库（端口3306）
- 后端Spring Boot服务（端口8080）
- 前端React应用（端口80）

### 2. 访问应用

- **前端界面**: 打开浏览器访问 http://localhost
- **后端API**: http://localhost:8080/api/articles

### 3. 查看服务状态

```bash
# 查看所有服务状态
docker-compose ps

# 查看日志
docker-compose logs -f

# 查看后端日志
docker-compose logs -f backend

# 查看前端日志
docker-compose logs -f frontend

# 查看数据库日志
docker-compose logs -f mysql
```

### 4. 停止服务

```bash
docker-compose down
```

### 5. 清理数据（重新开始）

```bash
# 停止并删除所有数据
docker-compose down -v
```

---

## 方式二：本地开发模式

适合需要修改代码的开发场景。

### 前置要求

- Java 17+
- Node.js 18+
- Maven 3.6+
- MySQL 8.0（或使用Docker运行MySQL）

### 步骤1：启动MySQL

```bash
# 使用Docker启动MySQL（推荐）
docker run -d \
  --name blog-mysql \
  -e MYSQL_ROOT_PASSWORD=root123 \
  -e MYSQL_DATABASE=blogdb \
  -p 3306:3306 \
  mysql:8.0

# 等待几秒后初始化数据库
docker exec -i blog-mysql mysql -uroot -proot123 blogdb < database/init.sql
```

### 步骤2：启动后端

```bash
cd backend

# 安装依赖并启动（首次运行）
mvn clean install
mvn spring-boot:run

# 或者使用IDE运行 BlogApplication.java
```

后端会在 http://localhost:8080 启动

### 步骤3：启动前端

```bash
# 新开一个终端窗口
cd frontend

# 安装依赖（首次运行）
npm install

# 启动开发服务器
npm run dev
```

前端会在 http://localhost:3000 启动

### 步骤4：访问应用

打开浏览器访问 http://localhost:3000

---

## 方式三：构建Docker镜像并运行

### 1. 构建镜像

```bash
# 构建后端镜像
cd backend
docker build -t blog-backend:latest .

# 构建前端镜像
cd ../frontend
docker build -t blog-frontend:latest .
```

### 2. 运行容器

```bash
# 启动MySQL
docker run -d \
  --name blog-mysql \
  -e MYSQL_ROOT_PASSWORD=root123 \
  -e MYSQL_DATABASE=blogdb \
  -p 3306:3306 \
  -v mysql_data:/var/lib/mysql \
  mysql:8.0

# 等待MySQL就绪
sleep 10

# 初始化数据库
docker exec -i blog-mysql mysql -uroot -proot123 blogdb < database/init.sql

# 启动后端
docker run -d \
  --name blog-backend \
  --link blog-mysql:mysql \
  -e DB_HOST=mysql \
  -e DB_PORT=3306 \
  -e DB_NAME=blogdb \
  -e DB_USER=root \
  -e DB_PASSWORD=root123 \
  -p 8080:8080 \
  blog-backend:latest

# 启动前端
docker run -d \
  --name blog-frontend \
  -p 80:80 \
  blog-frontend:latest
```

### 3. 访问应用

- 前端: http://localhost
- 后端API: http://localhost:8080/api/articles

---

## 方式四：部署到Kubernetes/CCE

### 前置要求

- Kubernetes集群（或华为云CCE）
- kubectl命令行工具
- 已构建并推送镜像到镜像仓库

### 步骤1：准备镜像

```bash
# 构建镜像
cd backend
docker build -t blog-backend:latest .

cd ../frontend
docker build -t blog-frontend:latest .

# 标记镜像（以华为云SWR为例）
docker tag blog-backend:latest swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-backend:latest
docker tag blog-frontend:latest swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-frontend:latest

# 登录镜像仓库
docker login swr.cn-north-4.myhuaweicloud.com

# 推送镜像
docker push swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-backend:latest
docker push swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-frontend:latest
```

### 步骤2：修改配置文件

编辑 `k8s/backend-deployment.yaml` 和 `k8s/frontend-deployment.yaml`，将镜像地址替换为你的镜像仓库地址：

```yaml
# 在 backend-deployment.yaml 中修改
image: swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-backend:latest

# 在 frontend-deployment.yaml 中修改
image: swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-frontend:latest
```

### 步骤3：部署应用

```bash
# 按顺序部署
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/mysql-deployment.yaml

# 等待MySQL就绪
kubectl wait --for=condition=ready pod -l app=mysql --timeout=300s

# 部署后端和前端
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml

# 部署自动伸缩和负载均衡
kubectl apply -f k8s/hpa.yaml
kubectl apply -f k8s/ingress.yaml
```

### 步骤4：验证部署

```bash
# 查看Pod状态
kubectl get pods

# 查看服务
kubectl get services

# 查看Ingress
kubectl get ingress

# 查看HPA
kubectl get hpa
```

### 步骤5：访问应用

根据Ingress配置访问，或使用端口转发：

```bash
# 端口转发到前端
kubectl port-forward service/frontend-service 80:80

# 然后访问 http://localhost
```

---

## 压力测试

### 1. 安装JMeter

```bash
# macOS
brew install jmeter

# Linux
sudo apt-get install jmeter

# Windows: 从官网下载 https://jmeter.apache.org/download_jmeter.cgi
```

### 2. 运行测试

```bash
cd jmeter

# 给脚本执行权限
chmod +x run-test.sh

# 运行测试（50并发用户，循环10次）
./run-test.sh 50 10 0 localhost 8080
```

### 3. 分析结果

```bash
cd scripts

# 安装Python依赖
pip install -r requirements.txt

# 分析结果（替换为实际的结果文件路径）
python analyze-results.py ../jmeter/results/20240101_120000_50users/results.csv

# 生成图表
python generate-charts.py ../jmeter/results/20240101_120000_50users/results.csv
```

图表会生成在 `scripts/charts/` 目录下。

---

## 常见问题

### 1. 端口被占用

```bash
# 查看端口占用
# Windows
netstat -ano | findstr :8080
# Linux/Mac
lsof -i :8080

# 修改端口（在docker-compose.yml中修改）
```

### 2. 数据库连接失败

- 检查MySQL是否运行：`docker ps` 或 `kubectl get pods`
- 检查数据库密码是否正确
- 检查网络连接

### 3. 前端无法访问后端

- 检查后端是否运行：访问 http://localhost:8080/actuator/health
- 检查CORS配置
- 检查前端API地址配置

### 4. Docker构建失败

```bash
# 清理Docker缓存
docker system prune -a

# 重新构建
docker-compose build --no-cache
```

### 5. Kubernetes Pod无法启动

```bash
# 查看Pod日志
kubectl logs <pod-name>

# 查看Pod详情
kubectl describe pod <pod-name>

# 检查镜像是否正确
kubectl get pod <pod-name> -o jsonpath='{.spec.containers[0].image}'
```

---

## 功能使用说明

### 创建文章

1. 点击右上角"写文章"按钮
2. 填写标题、内容、作者、分类
3. 点击"创建"按钮

### 查看文章

1. 在首页文章列表中点击"查看"按钮
2. 或直接点击文章标题

### 编辑文章

1. 在文章列表或详情页点击"编辑"按钮
2. 修改内容后点击"更新"

### 删除文章

1. 在文章列表中点击"删除"按钮
2. 确认删除

---

## 下一步

- 查看 [README.md](README.md) 了解详细文档
- 查看 [k8s/README.md](k8s/README.md) 了解K8s部署详情
- 查看 [jmeter/README.md](jmeter/README.md) 了解压力测试详情



