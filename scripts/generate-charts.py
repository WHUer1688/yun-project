#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成压力测试结果图表
需要安装: pip install matplotlib pandas
"""

import csv
import sys
import os
import matplotlib
matplotlib.use('Agg')  # 非交互式后端
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

def parse_jmeter_csv(csv_file):
    """解析JMeter CSV结果文件"""
    data = []
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    data.append({
                        'timestamp': int(row.get('timeStamp', 0)),
                        'elapsed': int(row.get('elapsed', 0)),
                        'label': row.get('label', ''),
                        'success': row.get('success', 'true').lower() == 'true',
                        'latency': int(row.get('Latency', 0)),
                    })
                except (ValueError, KeyError):
                    continue
    except Exception as e:
        print(f"错误: 读取文件失败: {e}")
        sys.exit(1)
    
    return pd.DataFrame(data)

def generate_charts(df, output_dir='charts'):
    """生成图表"""
    if df.empty:
        print("错误: 没有数据可绘制")
        return
    
    os.makedirs(output_dir, exist_ok=True)
    
    # 转换时间戳为相对时间（秒）
    if len(df) > 1:
        start_time = df['timestamp'].min()
        df['relative_time'] = (df['timestamp'] - start_time) / 1000
    else:
        df['relative_time'] = 0
    
    # 1. 响应时间分布图
    plt.figure(figsize=(12, 6))
    plt.hist(df['elapsed'], bins=50, edgecolor='black', alpha=0.7)
    plt.xlabel('响应时间 (毫秒)')
    plt.ylabel('请求数量')
    plt.title('响应时间分布图')
    plt.grid(True, alpha=0.3)
    plt.savefig(f'{output_dir}/response_time_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 已生成: {output_dir}/response_time_distribution.png")
    
    # 2. 响应时间趋势图
    plt.figure(figsize=(14, 6))
    # 按时间窗口聚合（每10秒）
    if len(df) > 100:
        df['time_window'] = (df['relative_time'] // 10) * 10
        time_series = df.groupby('time_window')['elapsed'].agg(['mean', 'median', 'max']).reset_index()
        plt.plot(time_series['time_window'], time_series['mean'], label='平均响应时间', linewidth=2)
        plt.plot(time_series['time_window'], time_series['median'], label='中位数响应时间', linewidth=2)
        plt.plot(time_series['time_window'], time_series['max'], label='最大响应时间', linewidth=1, alpha=0.7)
    else:
        plt.plot(df['relative_time'], df['elapsed'], label='响应时间', linewidth=1, alpha=0.7)
    plt.xlabel('测试时间 (秒)')
    plt.ylabel('响应时间 (毫秒)')
    plt.title('响应时间趋势图')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(f'{output_dir}/response_time_trend.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"✓ 已生成: {output_dir}/response_time_trend.png")
    
    # 3. 吞吐量（TPS）趋势图
    if len(df) > 1:
        plt.figure(figsize=(14, 6))
        # 按时间窗口计算TPS
        df['time_window'] = (df['relative_time'] // 10) * 10
        tps_data = df.groupby('time_window').size().reset_index(name='count')
        tps_data['tps'] = tps_data['count'] / 10  # 每10秒的请求数转换为TPS
        
        plt.plot(tps_data['time_window'], tps_data['tps'], label='吞吐量 (TPS)', linewidth=2, color='green')
        plt.xlabel('测试时间 (秒)')
        plt.ylabel('吞吐量 (请求/秒)')
        plt.title('吞吐量趋势图')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(f'{output_dir}/throughput_trend.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ 已生成: {output_dir}/throughput_trend.png")
    
    # 4. 各端点响应时间对比
    if 'label' in df.columns and df['label'].nunique() > 1:
        plt.figure(figsize=(12, 6))
        endpoint_stats = df.groupby('label')['elapsed'].agg(['mean', 'median', 'max']).reset_index()
        x = np.arange(len(endpoint_stats))
        width = 0.25
        
        plt.bar(x - width, endpoint_stats['mean'], width, label='平均', alpha=0.8)
        plt.bar(x, endpoint_stats['median'], width, label='中位数', alpha=0.8)
        plt.bar(x + width, endpoint_stats['max'], width, label='最大', alpha=0.8)
        
        plt.xlabel('API端点')
        plt.ylabel('响应时间 (毫秒)')
        plt.title('各端点响应时间对比')
        plt.xticks(x, endpoint_stats['label'], rotation=45, ha='right')
        plt.legend()
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.savefig(f'{output_dir}/endpoint_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ 已生成: {output_dir}/endpoint_comparison.png")
    
    # 5. 成功率统计
    if 'success' in df.columns:
        plt.figure(figsize=(8, 6))
        success_count = df['success'].sum()
        fail_count = len(df) - success_count
        labels = ['成功', '失败']
        sizes = [success_count, fail_count]
        colors = ['#2ecc71', '#e74c3c']
        
        plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        plt.title('请求成功率统计')
        plt.axis('equal')
        plt.savefig(f'{output_dir}/success_rate.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ 已生成: {output_dir}/success_rate.png")
    
    # 6. 响应时间箱线图（按端点）
    if 'label' in df.columns and df['label'].nunique() > 1:
        plt.figure(figsize=(12, 6))
        labels = df['label'].unique()
        data_by_label = [df[df['label'] == label]['elapsed'].values for label in labels]
        
        plt.boxplot(data_by_label, labels=labels)
        plt.xlabel('API端点')
        plt.ylabel('响应时间 (毫秒)')
        plt.title('各端点响应时间箱线图')
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.savefig(f'{output_dir}/response_time_boxplot.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✓ 已生成: {output_dir}/response_time_boxplot.png")
    
    print(f"\n所有图表已生成到目录: {output_dir}/")

def main():
    if len(sys.argv) < 2:
        print("使用方法: python generate-charts.py <jmeter_results.csv> [output_dir]")
        sys.exit(1)
    
    csv_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else 'charts'
    
    if not os.path.exists(csv_file):
        print(f"错误: 文件不存在: {csv_file}")
        sys.exit(1)
    
    print(f"正在读取: {csv_file}")
    df = parse_jmeter_csv(csv_file)
    print(f"共读取 {len(df)} 条记录")
    
    print("\n正在生成图表...")
    generate_charts(df, output_dir)
    print("\n完成！")

if __name__ == '__main__':
    try:
        main()
    except ImportError as e:
        print(f"错误: 缺少必要的库，请安装: pip install matplotlib pandas numpy")
        sys.exit(1)



