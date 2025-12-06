# Docker镜像加速器配置指南

由于网络问题无法从Docker Hub拉取镜像，需要配置Docker镜像加速器。

## 方法一：通过Docker Desktop配置（推荐）

1. 打开Docker Desktop
2. 点击设置（Settings/Preferences）
3. 选择 Docker Engine
4. 在JSON配置中添加以下内容：

```json
{
  "registry-mirrors": [
    "https://dockerproxy.com",
    "https://docker.m.daocloud.io",
    "https://cr.console.aliyun.com",
    "https://ccr.ccs.tencentyun.com",
    "https://hub-mirror.c.163.com",
    "https://mirror.baidubce.com",
    "https://docker.nju.edu.cn",
    "https://docker.mirrors.sjtug.sjtu.edu.cn",
    "https://github.com/ustclug/mirrorrequest",
    "https://registry.docker-cn.com"
  ]
}
```

5. 点击 Apply & Restart

## 方法二：手动编辑配置文件

### Windows (Docker Desktop)

编辑文件：`C:\Users\你的用户名\.docker\daemon.json`

如果文件不存在，创建它；如果已存在，添加 `registry-mirrors` 配置：

```json
{
  "builder": {
    "gc": {
      "defaultKeepStorage": "20GB",
      "enabled": true
    }
  },
  "experimental": false,
  "registry-mirrors": [
    "https://dockerproxy.com",
    "https://docker.m.daocloud.io",
    "https://cr.console.aliyun.com",
    "https://ccr.ccs.tencentyun.com",
    "https://hub-mirror.c.163.com",
    "https://mirror.baidubce.com",
    "https://docker.nju.edu.cn",
    "https://docker.mirrors.sjtug.sjtu.edu.cn",
    "https://github.com/ustclug/mirrorrequest",
    "https://registry.docker-cn.com"
  ]
}
```

然后重启Docker Desktop。

## 验证配置

配置完成后，运行：

```bash
docker info | Select-String -Pattern "Registry"
```

或者：

```bash
docker info
```

查看输出中是否包含配置的镜像地址。

## 重新尝试构建

配置完成后，重新运行：

```bash
docker-compose up -d --build
```
