# 构建阶段
FROM node:18-alpine AS build
WORKDIR /app

# 复制package文件并安装依赖
COPY package.json ./
RUN npm install

# 复制源代码并构建
COPY . .
RUN npm run build

# 运行阶段 - 使用nginx服务静态文件
FROM nginx:alpine
WORKDIR /usr/share/nginx/html

# 从构建阶段复制构建产物
COPY --from=build /app/dist /usr/share/nginx/html

# 复制nginx配置
COPY nginx.conf /etc/nginx/conf.d/default.conf

# 暴露端口
EXPOSE 80

# 启动nginx
CMD ["nginx", "-g", "daemon off;"]


