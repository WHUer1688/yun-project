#!/bin/bash

# JMeter压力测试运行脚本
# 使用方法: ./run-test.sh [并发数] [循环次数] [测试时长(秒)]

CONCURRENT_USERS=${1:-50}
LOOPS=${2:-10}
DURATION=${3:-0}
HOST=${4:-localhost}
PORT=${5:-8080}

echo "=========================================="
echo "博客系统压力测试"
echo "=========================================="
echo "并发用户数: $CONCURRENT_USERS"
echo "循环次数: $LOOPS"
echo "测试时长: ${DURATION}秒 (0表示不限制)"
echo "目标地址: http://$HOST:$PORT"
echo "=========================================="

# 检查JMeter是否安装
if ! command -v jmeter &> /dev/null; then
    echo "错误: 未找到JMeter，请先安装JMeter"
    echo "安装方法:"
    echo "  macOS: brew install jmeter"
    echo "  Linux: sudo apt-get install jmeter"
    echo "  Windows: 从 https://jmeter.apache.org/download_jmeter.cgi 下载"
    exit 1
fi

# 创建结果目录
RESULTS_DIR="results/$(date +%Y%m%d_%H%M%S)_${CONCURRENT_USERS}users"
mkdir -p "$RESULTS_DIR"

# 运行JMeter测试
echo "开始运行测试..."
jmeter -n -t blog-test.jmx \
    -J HOST=$HOST \
    -J PORT=$PORT \
    -l "$RESULTS_DIR/results.csv" \
    -e -o "$RESULTS_DIR/html-report" \
    -J num_threads=$CONCURRENT_USERS \
    -J loops=$LOOPS \
    -J duration=$DURATION

echo "测试完成！"
echo "结果文件: $RESULTS_DIR/results.csv"
echo "HTML报告: $RESULTS_DIR/html-report/index.html"



