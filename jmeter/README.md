# JMeter压力测试说明

## 安装JMeter

### macOS
```bash
brew install jmeter
```

### Linux
```bash
sudo apt-get update
sudo apt-get install jmeter
```

### Windows
从 [Apache JMeter官网](https://jmeter.apache.org/download_jmeter.cgi) 下载并安装。

## 测试计划说明

`blog-test.jmx` 包含以下测试场景：

1. **获取文章列表** - GET /api/articles
2. **获取文章详情** - GET /api/articles/{id}
3. **创建文章** - POST /api/articles

## 运行测试

### 方法1: 使用脚本（推荐）

```bash
cd jmeter
chmod +x run-test.sh

# 基本用法
./run-test.sh

# 自定义参数
./run-test.sh [并发数] [循环次数] [测试时长(秒)] [主机] [端口]

# 示例
./run-test.sh 50 10 0 localhost 8080
./run-test.sh 100 20 300 192.168.1.100 8080
```

### 方法2: 使用JMeter GUI

```bash
jmeter -t blog-test.jmx
```

在GUI中可以：
- 修改并发用户数
- 修改循环次数
- 查看实时结果
- 调整测试参数

### 方法3: 命令行非GUI模式

```bash
jmeter -n -t blog-test.jmx \
  -l results/results.csv \
  -e -o results/html-report \
  -J HOST=localhost \
  -J PORT=8080
```

## 测试结果

测试结果会保存在 `results/` 目录下：

- `results.csv`: CSV格式的测试结果
- `html-report/`: HTML格式的测试报告

## 分析结果

### 使用Python脚本分析

```bash
cd scripts

# 安装依赖
pip install -r requirements.txt

# 分析结果
python analyze-results.py ../jmeter/results/xxx/results.csv

# 生成图表
python generate-charts.py ../jmeter/results/xxx/results.csv
```

### 查看HTML报告

打开 `results/html-report/index.html` 查看详细的HTML报告。

## 测试场景建议

### 轻量级测试
- 并发用户: 10-50
- 循环次数: 10-20
- 适合: 功能验证

### 中等压力测试
- 并发用户: 50-100
- 循环次数: 20-50
- 适合: 性能基准测试

### 高压力测试
- 并发用户: 100-500
- 循环次数: 50-100
- 适合: 极限压力测试

### 长时间稳定性测试
- 并发用户: 50-100
- 测试时长: 3600秒（1小时）
- 适合: 稳定性验证

## 关键指标

- **响应时间**: 平均、中位数、P95、P99
- **吞吐量(TPS)**: 每秒处理的请求数
- **成功率**: 成功请求占总请求的百分比
- **错误率**: 失败请求的百分比

## 注意事项

1. 测试前确保应用已正常运行
2. 根据实际情况调整并发数和循环次数
3. 监控服务器资源使用情况（CPU、内存）
4. 测试环境应与生产环境尽可能相似
5. 避免在测试环境对生产数据造成影响

## 故障排查

### JMeter无法启动
- 检查Java环境: `java -version`
- 确保Java版本 >= 8

### 连接被拒绝
- 检查目标服务器是否运行
- 检查端口是否正确
- 检查防火墙设置

### 测试结果异常
- 检查网络连接
- 检查服务器资源是否充足
- 查看应用日志



