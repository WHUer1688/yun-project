#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JMeter测试结果分析脚本
解析CSV结果文件并生成统计信息
"""

import csv
import sys
import os
from collections import defaultdict
from datetime import datetime
import statistics

def parse_jmeter_csv(csv_file):
    """解析JMeter CSV结果文件"""
    results = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    result = {
                        'timestamp': int(row.get('timeStamp', 0)),
                        'elapsed': int(row.get('elapsed', 0)),
                        'label': row.get('label', ''),
                        'response_code': row.get('responseCode', ''),
                        'success': row.get('success', 'true').lower() == 'true',
                        'bytes': int(row.get('bytes', 0)),
                        'latency': int(row.get('Latency', 0)),
                        'connect_time': int(row.get('Connect', 0)),
                    }
                    results.append(result)
                except (ValueError, KeyError) as e:
                    print(f"警告: 跳过无效行: {e}")
                    continue
    except FileNotFoundError:
        print(f"错误: 文件未找到: {csv_file}")
        sys.exit(1)
    except Exception as e:
        print(f"错误: 读取文件失败: {e}")
        sys.exit(1)
    
    return results

def analyze_results(results):
    """分析测试结果"""
    if not results:
        print("错误: 没有测试结果数据")
        return None
    
    # 按标签分组
    by_label = defaultdict(list)
    for result in results:
        by_label[result['label']].append(result)
    
    analysis = {
        'total_requests': len(results),
        'total_time': (results[-1]['timestamp'] - results[0]['timestamp']) / 1000 if len(results) > 1 else 0,
        'by_endpoint': {}
    }
    
    # 统计总体
    elapsed_times = [r['elapsed'] for r in results]
    latency_times = [r['latency'] for r in results]
    success_count = sum(1 for r in results if r['success'])
    
    analysis['overall'] = {
        'total_requests': len(results),
        'successful_requests': success_count,
        'failed_requests': len(results) - success_count,
        'success_rate': (success_count / len(results) * 100) if results else 0,
        'avg_response_time': statistics.mean(elapsed_times) if elapsed_times else 0,
        'min_response_time': min(elapsed_times) if elapsed_times else 0,
        'max_response_time': max(elapsed_times) if elapsed_times else 0,
        'median_response_time': statistics.median(elapsed_times) if elapsed_times else 0,
        'p95_response_time': percentile(elapsed_times, 95) if elapsed_times else 0,
        'p99_response_time': percentile(elapsed_times, 99) if elapsed_times else 0,
        'avg_latency': statistics.mean(latency_times) if latency_times else 0,
        'throughput': len(results) / analysis['total_time'] if analysis['total_time'] > 0 else 0,
    }
    
    # 按端点统计
    for label, endpoint_results in by_label.items():
        endpoint_elapsed = [r['elapsed'] for r in endpoint_results]
        endpoint_latency = [r['latency'] for r in endpoint_results]
        endpoint_success = sum(1 for r in endpoint_results if r['success'])
        
        analysis['by_endpoint'][label] = {
            'total_requests': len(endpoint_results),
            'successful_requests': endpoint_success,
            'failed_requests': len(endpoint_results) - endpoint_success,
            'success_rate': (endpoint_success / len(endpoint_results) * 100) if endpoint_results else 0,
            'avg_response_time': statistics.mean(endpoint_elapsed) if endpoint_elapsed else 0,
            'min_response_time': min(endpoint_elapsed) if endpoint_elapsed else 0,
            'max_response_time': max(endpoint_elapsed) if endpoint_elapsed else 0,
            'median_response_time': statistics.median(endpoint_elapsed) if endpoint_elapsed else 0,
            'p95_response_time': percentile(endpoint_elapsed, 95) if endpoint_elapsed else 0,
            'p99_response_time': percentile(endpoint_elapsed, 99) if endpoint_elapsed else 0,
            'avg_latency': statistics.mean(endpoint_latency) if endpoint_latency else 0,
        }
    
    return analysis

def percentile(data, p):
    """计算百分位数"""
    if not data:
        return 0
    sorted_data = sorted(data)
    index = int(len(sorted_data) * p / 100)
    if index >= len(sorted_data):
        index = len(sorted_data) - 1
    return sorted_data[index]

def print_analysis(analysis):
    """打印分析结果"""
    if not analysis:
        return
    
    print("\n" + "="*80)
    print("测试结果分析报告")
    print("="*80)
    
    overall = analysis['overall']
    print(f"\n【总体统计】")
    print(f"  总请求数: {overall['total_requests']}")
    print(f"  成功请求: {overall['successful_requests']}")
    print(f"  失败请求: {overall['failed_requests']}")
    print(f"  成功率: {overall['success_rate']:.2f}%")
    print(f"  总耗时: {analysis['total_time']:.2f}秒")
    print(f"  吞吐量(TPS): {overall['throughput']:.2f}")
    print(f"\n【响应时间统计】(毫秒)")
    print(f"  平均响应时间: {overall['avg_response_time']:.2f}ms")
    print(f"  最小响应时间: {overall['min_response_time']:.2f}ms")
    print(f"  最大响应时间: {overall['max_response_time']:.2f}ms")
    print(f"  中位数响应时间: {overall['median_response_time']:.2f}ms")
    print(f"  P95响应时间: {overall['p95_response_time']:.2f}ms")
    print(f"  P99响应时间: {overall['p99_response_time']:.2f}ms")
    print(f"  平均延迟: {overall['avg_latency']:.2f}ms")
    
    print(f"\n【各端点统计】")
    for label, stats in analysis['by_endpoint'].items():
        print(f"\n  {label}:")
        print(f"    请求数: {stats['total_requests']}")
        print(f"    成功率: {stats['success_rate']:.2f}%")
        print(f"    平均响应时间: {stats['avg_response_time']:.2f}ms")
        print(f"    P95响应时间: {stats['p95_response_time']:.2f}ms")
    
    print("\n" + "="*80)

def main():
    if len(sys.argv) < 2:
        print("使用方法: python analyze-results.py <jmeter_results.csv>")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    if not os.path.exists(csv_file):
        print(f"错误: 文件不存在: {csv_file}")
        sys.exit(1)
    
    print(f"正在分析: {csv_file}")
    results = parse_jmeter_csv(csv_file)
    analysis = analyze_results(results)
    print_analysis(analysis)
    
    # 保存分析结果到文件
    output_file = csv_file.replace('.csv', '_analysis.txt')
    with open(output_file, 'w', encoding='utf-8') as f:
        import sys
        old_stdout = sys.stdout
        sys.stdout = f
        print_analysis(analysis)
        sys.stdout = old_stdout
    print(f"\n分析结果已保存到: {output_file}")

if __name__ == '__main__':
    main()



