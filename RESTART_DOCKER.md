# 重要：需要重启Docker Desktop

我已经更新了Docker配置文件，添加了镜像加速器。

## 下一步操作

**请按照以下步骤操作：**

1. **重启Docker Desktop**
   - 右键点击系统托盘中的Docker图标
   - 选择 "Restart Docker Desktop"
   - 或者完全退出Docker Desktop后重新启动

2. **验证配置是否生效**
   重启后，在PowerShell中运行：
   ```powershell
   docker info
   ```
   查看输出中是否包含 "Registry Mirrors" 和配置的镜像地址

3. **重新尝试构建项目**
   ```powershell
   docker-compose up -d --build
   ```

## 如果通过Docker Desktop GUI配置（更可靠）

如果直接编辑配置文件不生效，请：

1. 打开Docker Desktop
2. 点击右上角设置图标（齿轮）
3. 选择 "Docker Engine"
4. 在JSON编辑器中，添加或更新 `registry-mirrors` 配置
5. 点击 "Apply & Restart"

## 配置内容

```json
{
  "registry-mirrors": [
    "https://dockerproxy.com",
    "https://docker.m.daocloud.io",
    "https://hub-mirror.c.163.com",
    "https://mirror.baidubce.com",
    "https://docker.nju.edu.cn",
    "https://docker.mirrors.sjtug.sjtu.edu.cn",
    "https://registry.docker-cn.com"
  ]
}
```


