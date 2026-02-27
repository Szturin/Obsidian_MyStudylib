import matplotlib.pyplot as plt
import numpy as np

# --- 1. 学术规范配置 ---
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['font.size'] = 10.5 # 五号字
plt.rcParams['axes.unicode_minus'] = False 

# 数据准备
labels = ['FP32 (CPU)', 'FP16 (CPU)', 'INT8 (BPU)']
size_mb = [94.6, 47.3, 23.7]      # 模型大小
latency_ms = [119.2, 78.5, 46.2]  # 推理时延
accuracy = [94.50, 94.33, 92.65]  # 准确率

x = np.arange(len(labels))
width = 0.35

# --- 2. 绘图开始 ---
fig, ax1 = plt.subplots(figsize=(8, 5), dpi=300)

# 绘制时延和体积的柱状图
rects1 = ax1.bar(x - width/2, size_mb, width, label='Model Size (MB)', color='#E3F2FD', edgecolor='#1976D2', linewidth=1.5)
rects2 = ax1.bar(x + width/2, latency_ms, width, label='Latency (ms)', color='#F5F5F5', edgecolor='#455A64', linewidth=1.5)

# 设置左轴
ax1.set_ylabel('Size (MB) / Latency (ms)', fontsize=11, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(labels, fontsize=10.5)
ax1.set_ylim(0, 140)
ax1.legend(loc='upper left', frameon=True, fontsize=9)

# 绘制准确率折线图 (双轴)
ax2 = ax1.twinx()
ax2.plot(x, accuracy, color='#B71C1C', marker='s', markersize=8, linewidth=2, label='Accuracy (%)')
ax2.set_ylabel('Accuracy (%)', color='#B71C1C', fontsize=11, fontweight='bold')
ax2.set_ylim(90, 96)
ax2.tick_params(axis='y', labelcolor='#B71C1C')

# 添加数值标注
def autolabel(rects, ax):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.1f}', xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9)

autolabel(rects1, ax1)
autolabel(rects2, ax1)

# 标题
plt.title('Performance Comparison of Quantization Strategies on RDK X5', fontsize=12, fontweight='bold', pad=20)
plt.grid(axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()

# 保存
plt.savefig('rdk_x5_resnet50_quant_comparison.png', bbox_inches='tight')
plt.show()