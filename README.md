# 云平台高可用博客系统

一个基于Spring Boot + React开发的博客系统，支持Docker容器化部署、Kubernetes/CCE高可用部署、负载均衡和弹性伸缩。

## 项目概述

本项目是一个完整的博客Web应用，包含以下特性：

- ✅ 完整的博客功能（文章CRUD操作）
- ✅ 前后端分离架构
- ✅ MySQL数据库支持
- ✅ Docker容器化
- ✅ Kubernetes/CCE部署配置
- ✅ 负载均衡和弹性伸缩
- ✅ 压力测试和分析工具

## 技术栈

### 后端
- **框架**: Spring Boot 3.1.5
- **语言**: Java 17
- **数据库**: MySQL 8.0
- **ORM**: Spring Data JPA
- **构建工具**: Maven

### 前端
- **框架**: React 18 + TypeScript
- **UI库**: Ant Design 5
- **构建工具**: Vite
- **路由**: React Router 6

### 部署
- **容器化**: Docker + Docker Compose
- **编排**: Kubernetes / 华为云CCE
- **负载均衡**: Kubernetes Service + Ingress
- **自动伸缩**: Horizontal Pod Autoscaler (HPA)

### 测试
- **压力测试**: Apache JMeter
- **分析工具**: Python脚本（matplotlib, pandas）

## 项目结构

```
yun/
├── backend/                  # Spring Boot后端
│   ├── src/main/java/
│   │   └── com/blog/
│   │       ├── controller/   # REST控制器
│   │       ├── service/      # 业务逻辑
│   │       ├── repository/   # 数据访问
│   │       ├── entity/       # 实体类
│   │       └── config/       # 配置类
│   ├── src/main/resources/
│   │   └── application.yml   # 应用配置
│   ├── pom.xml              # Maven配置
│   └── Dockerfile           # 后端Dockerfile
├── frontend/                 # React前端
│   ├── src/
│   │   ├── components/      # UI组件
│   │   ├── pages/           # 页面组件
│   │   ├── services/        # API服务
│   │   └── App.tsx
│   ├── package.json
│   ├── vite.config.ts
│   ├── Dockerfile           # 前端Dockerfile
│   └── nginx.conf           # Nginx配置
├── database/                 # 数据库相关
│   └── init.sql             # 数据库初始化脚本
├── k8s/                      # Kubernetes部署配置
│   ├── configmap.yaml       # 配置映射
│   ├── secret.yaml          # 密钥
│   ├── mysql-deployment.yaml # MySQL部署
│   ├── backend-deployment.yaml # 后端部署
│   ├── frontend-deployment.yaml # 前端部署
│   ├── hpa.yaml             # 水平自动伸缩
│   └── ingress.yaml         # 入口配置
├── jmeter/                   # 压力测试
│   ├── blog-test.jmx        # JMeter测试计划
│   └── run-test.sh          # 测试运行脚本
├── scripts/                  # 工具脚本
│   ├── analyze-results.py   # 结果分析
│   ├── generate-charts.py   # 图表生成
│   └── requirements.txt     # Python依赖
├── docker-compose.yml        # Docker Compose配置
└── README.md                # 项目文档
```

## 快速开始

### 前置要求

- Java 17+
- Node.js 18+
- Docker & Docker Compose
- Maven 3.6+
- MySQL 8.0+ (或使用Docker)

### 开发环境部署

#### 1. 使用Docker Compose（推荐）

```bash
# 启动所有服务（前端+后端+MySQL）
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

服务访问地址：
- 前端: http://localhost:80
- 后端API: http://localhost:8080/api
- MySQL: localhost:3306

#### 2. 本地开发模式

**启动后端：**
```bash
cd backend
mvn clean install
mvn spring-boot:run
```

**启动前端：**
```bash
cd frontend
npm install
npm run dev
```

**启动MySQL：**
```bash
# 使用Docker启动MySQL
docker run -d \
  --name blog-mysql \
  -e MYSQL_ROOT_PASSWORD=root123 \
  -e MYSQL_DATABASE=blogdb \
  -p 3306:3306 \
  mysql:8.0

# 初始化数据库
mysql -h localhost -u root -proot123 blogdb < database/init.sql
```

### 构建Docker镜像

```bash
# 构建后端镜像
cd backend
docker build -t blog-backend:latest .

# 构建前端镜像
cd frontend
docker build -t blog-frontend:latest .
```

## Kubernetes/CCE部署

### 前置要求

- Kubernetes集群（或华为云CCE）
- kubectl命令行工具
- 已构建并推送Docker镜像到镜像仓库

### 部署步骤

#### 1. 准备镜像

将镜像推送到容器镜像服务（如华为云SWR）：

```bash
# 标记镜像
docker tag blog-backend:latest swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-backend:latest
docker tag blog-frontend:latest swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-frontend:latest

# 推送镜像
docker push swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-backend:latest
docker push swr.cn-north-4.myhuaweicloud.com/your-namespace/blog-frontend:latest
```

#### 2. 修改配置文件

编辑 `k8s/backend-deployment.yaml` 和 `k8s/frontend-deployment.yaml`，将镜像地址替换为你的镜像仓库地址。

#### 3. 部署应用

```bash
# 创建命名空间（如果需要）
kubectl create namespace blog

# 部署配置和密钥
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml

# 部署MySQL
kubectl apply -f k8s/mysql-deployment.yaml

# 等待MySQL就绪
kubectl wait --for=condition=ready pod -l app=mysql --timeout=300s

# 部署后端
kubectl apply -f k8s/backend-deployment.yaml

# 部署前端
kubectl apply -f k8s/frontend-deployment.yaml

# 部署HPA（自动伸缩）
kubectl apply -f k8s/hpa.yaml

# 部署Ingress（负载均衡）
kubectl apply -f k8s/ingress.yaml
```

#### 4. 验证部署

```bash
# 查看Pod状态
kubectl get pods

# 查看Service
kubectl get services

# 查看HPA状态
kubectl get hpa

# 查看Ingress
kubectl get ingress
```

#### 5. 访问应用

根据Ingress配置，访问应用：
- 如果配置了域名：http://blog.example.com
- 如果使用NodePort：通过节点IP和端口访问

## 功能说明

### API接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/articles` | 获取文章列表（支持分页） |
| GET | `/api/articles/{id}` | 获取文章详情 |
| POST | `/api/articles` | 创建文章 |
| PUT | `/api/articles/{id}` | 更新文章 |
| DELETE | `/api/articles/{id}` | 删除文章 |

### 前端页面

- **首页** (`/`): 文章列表，支持分页、查看、编辑、删除
- **文章详情** (`/article/:id`): 查看文章完整内容
- **创建文章** (`/article/new`): 创建新文章
- **编辑文章** (`/article/edit/:id`): 编辑已有文章

## 压力测试

### 使用JMeter进行压力测试

#### 1. 安装JMeter

```bash
# macOS
brew install jmeter

# Linux
sudo apt-get install jmeter

# Windows: 从 https://jmeter.apache.org/download_jmeter.cgi 下载
```

#### 2. 运行测试

```bash
cd jmeter

# 使用脚本运行（推荐）
chmod +x run-test.sh
./run-test.sh [并发数] [循环次数] [测试时长] [主机] [端口]

# 示例：50并发用户，循环10次
./run-test.sh 50 10 0 localhost 8080

# 或直接使用JMeter GUI
jmeter -t blog-test.jmx
```

#### 3. 分析结果

```bash
cd scripts

# 安装Python依赖
pip install -r requirements.txt

# 分析测试结果
python analyze-results.py ../jmeter/results/xxx/results.csv

# 生成图表
python generate-charts.py ../jmeter/results/xxx/results.csv
```

生成的图表包括：
- 响应时间分布图
- 响应时间趋势图
- 吞吐量（TPS）趋势图
- 各端点响应时间对比
- 成功率统计
- 响应时间箱线图

## 高可用配置说明

### 负载均衡

- **Service**: 使用ClusterIP类型的Service，自动负载均衡到所有后端Pod
- **Ingress**: 配置Ingress实现外部访问和路由

### 弹性伸缩（HPA）

配置了水平自动伸缩策略：

**后端HPA：**
- 最小副本数: 2
- 最大副本数: 10
- 触发条件: CPU使用率 > 70% 或 内存使用率 > 80%

**前端HPA：**
- 最小副本数: 2
- 最大副本数: 5
- 触发条件: CPU使用率 > 70%

### 健康检查

所有服务都配置了健康检查：
- **Liveness Probe**: 检测容器是否存活
- **Readiness Probe**: 检测容器是否就绪

### 资源限制

为每个容器设置了资源请求和限制：
- **后端**: 请求 512Mi内存/250m CPU，限制 1Gi内存/1000m CPU
- **前端**: 请求 128Mi内存/100m CPU，限制 256Mi内存/500m CPU
- **MySQL**: 请求 512Mi内存/250m CPU，限制 1Gi内存/500m CPU

## 数据库设计

### articles表

| 字段 | 类型 | 说明 |
|------|------|------|
| id | BIGINT | 主键，自增 |
| title | VARCHAR(200) | 文章标题 |
| content | TEXT | 文章内容 |
| author | VARCHAR(50) | 作者 |
| category | VARCHAR(50) | 分类 |
| created_at | DATETIME | 创建时间 |
| updated_at | DATETIME | 更新时间 |

## 环境变量配置

### 后端环境变量

- `DB_HOST`: 数据库主机（默认: localhost）
- `DB_PORT`: 数据库端口（默认: 3306）
- `DB_NAME`: 数据库名称（默认: blogdb）
- `DB_USER`: 数据库用户名（默认: root）
- `DB_PASSWORD`: 数据库密码

### 前端环境变量

- `VITE_API_BASE_URL`: 后端API地址（默认: http://localhost:8080/api）

## 故障排查

### 常见问题

1. **数据库连接失败**
   - 检查MySQL服务是否运行
   - 验证数据库连接配置
   - 检查网络连接

2. **前端无法访问后端API**
   - 检查CORS配置
   - 验证API地址配置
   - 检查后端服务是否正常运行

3. **Kubernetes Pod无法启动**
   - 检查镜像是否正确推送
   - 查看Pod日志: `kubectl logs <pod-name>`
   - 检查资源限制是否合理

4. **HPA不工作**
   - 检查metrics-server是否安装
   - 验证资源指标是否可用: `kubectl top pods`
   - 检查HPA配置: `kubectl describe hpa <hpa-name>`

## 开发指南

### 添加新功能

1. **后端**: 在对应的包下添加Controller、Service、Repository
2. **前端**: 在`src/pages`下添加新页面，在`src/services/api.ts`中添加API调用
3. **数据库**: 修改实体类，JPA会自动更新表结构（开发环境）

### 代码规范

- 后端使用Java标准命名规范
- 前端使用TypeScript，遵循React最佳实践
- 提交前运行代码检查

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 联系方式

如有问题，请提交Issue或联系项目维护者。



