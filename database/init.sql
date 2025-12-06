-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS blogdb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE blogdb;

-- 创建文章表
CREATE TABLE IF NOT EXISTS articles (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    author VARCHAR(50),
    category VARCHAR(50),
    created_at DATETIME NOT NULL,
    updated_at DATETIME,
    INDEX idx_category (category),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 插入示例数据
INSERT INTO articles (title, content, author, category, created_at, updated_at) VALUES
('欢迎使用博客系统', '这是一个基于Spring Boot和React开发的博客系统，支持高可用部署和弹性伸缩。', '系统管理员', '技术', NOW(), NOW()),
('Docker容器化实践', 'Docker是一个开源的容器化平台，可以帮助我们快速部署应用。', '开发者', '技术', NOW(), NOW()),
('Kubernetes部署指南', 'Kubernetes是容器编排平台，可以实现应用的自动扩缩容和负载均衡。', '运维工程师', '运维', NOW(), NOW());



