# Kubernetes/CCE部署说明

## 部署顺序

按照以下顺序部署应用：

1. **ConfigMap和Secret** - 应用配置和敏感信息
2. **MySQL** - 数据库服务
3. **后端服务** - Spring Boot应用
4. **前端服务** - React应用
5. **HPA** - 自动伸缩配置
6. **Ingress** - 入口和负载均衡

## 快速部署

```bash
# 一键部署所有资源
kubectl apply -f configmap.yaml
kubectl apply -f secret.yaml
kubectl apply -f mysql-deployment.yaml
kubectl wait --for=condition=ready pod -l app=mysql --timeout=300s
kubectl apply -f backend-deployment.yaml
kubectl apply -f frontend-deployment.yaml
kubectl apply -f hpa.yaml
kubectl apply -f ingress.yaml
```

## 删除部署

```bash
kubectl delete -f ingress.yaml
kubectl delete -f hpa.yaml
kubectl delete -f frontend-deployment.yaml
kubectl delete -f backend-deployment.yaml
kubectl delete -f mysql-deployment.yaml
kubectl delete -f secret.yaml
kubectl delete -f configmap.yaml
```

## 配置说明

### 修改镜像地址

在部署前，需要修改以下文件中的镜像地址：

- `backend-deployment.yaml`: 将 `blog-backend:latest` 替换为你的镜像地址
- `frontend-deployment.yaml`: 将 `blog-frontend:latest` 替换为你的镜像地址

### 修改数据库密码

编辑 `secret.yaml` 文件，修改 `DB_PASSWORD` 的值。

### 修改Ingress域名

编辑 `ingress.yaml` 文件，将 `blog.example.com` 替换为你的域名。

如果没有域名，可以注释掉 `rules` 部分，使用默认后端。

## 监控和调试

### 查看Pod状态

```bash
kubectl get pods -l app=backend
kubectl get pods -l app=frontend
kubectl get pods -l app=mysql
```

### 查看日志

```bash
# 后端日志
kubectl logs -f deployment/backend-deployment

# 前端日志
kubectl logs -f deployment/frontend-deployment

# MySQL日志
kubectl logs -f deployment/mysql-deployment
```

### 查看HPA状态

```bash
kubectl get hpa
kubectl describe hpa backend-hpa
```

### 查看资源使用情况

```bash
# 需要安装metrics-server
kubectl top pods
kubectl top nodes
```

## 扩缩容测试

### 手动扩缩容

```bash
# 扩展后端到5个副本
kubectl scale deployment backend-deployment --replicas=5

# 扩展前端到3个副本
kubectl scale deployment frontend-deployment --replicas=3
```

### 自动扩缩容

HPA会根据CPU和内存使用率自动调整副本数。可以通过压力测试触发自动扩容。

## 持久化存储

MySQL使用PersistentVolumeClaim (PVC) 存储数据。确保集群支持动态存储供应，或手动创建PV和PVC。

## 网络配置

### Service类型

- MySQL: ClusterIP（仅集群内访问）
- 后端: ClusterIP（通过Ingress暴露）
- 前端: ClusterIP（通过Ingress暴露）

### Ingress

需要安装Ingress Controller（如Nginx Ingress Controller）。

## 安全建议

1. 使用Secret管理敏感信息（密码、密钥等）
2. 配置网络策略限制Pod间通信
3. 使用TLS加密Ingress流量
4. 定期更新镜像和依赖
5. 配置资源限制防止资源耗尽



