import matplotlib.pyplot as plt
import numpy as np

# === 1. 环境配置：设置学术论文字体（五号字 ≈ 10.5pt） ===
plt.rcParams['font.sans-serif'] = ['SimHei']  # 中文显示
plt.rcParams['font.family'] = 'Times New Roman'  # 英文显示
plt.rcParams['axes.unicode_minus'] = False 
FONT_SIZE_MAIN = 10.5  # 五号字
FONT_SIZE_LABEL = 10.5

# === 2. 模拟数据生成（复刻原图趋势） ===
epochs = np.arange(1, 51)
# Validation Accuracy 模拟
acc_densenet = 1 - 0.3 * np.exp(-epochs/3) + np.random.normal(0, 0.002, 50)
acc_resnet = 1 - 0.45 * np.exp(-epochs/2.5) + np.random.normal(0, 0.003, 50)
acc_cnn = 0.97 - 0.6 * np.exp(-epochs/6) + np.random.normal(0, 0.008, 50)

# Validation Loss 模拟
loss_densenet = 0.1 + 1.2 * np.exp(-epochs/4) + np.random.normal(0, 0.005, 50)
loss_resnet = 0.12 + 2.0 * np.exp(-epochs/3) + np.random.normal(0, 0.008, 50)
loss_cnn = 0.2 + 2.5 * np.exp(-epochs/8) + np.random.normal(0, 0.02, 50)

# === 3. 绘图开始 ===
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6, 8), dpi=300)
plt.subplots_adjust(hspace=0.3) # 调整子图间距

# --- Top Subplot: Validation Accuracy ---
ax1.plot(epochs, acc_cnn, color='#757575', label='CNN', linewidth=1.5) # 深灰色
ax1.plot(epochs, acc_resnet, color='#0D47A1', label='ResNet50', linestyle='--', linewidth=1.8) # 深蓝色虚线
ax1.plot(epochs, acc_densenet, color='#B71C1C', label='DenseNet169', linewidth=1.8) # 学术红

ax1.set_title('Validation Accuracy', fontsize=FONT_SIZE_MAIN, fontweight='bold')
ax1.set_xlabel('Epoch', fontsize=FONT_SIZE_LABEL)
ax1.set_ylabel('Accuracy', fontsize=FONT_SIZE_LABEL)
ax1.set_ylim(0.5, 1.02)
ax1.grid(True, linestyle=':', alpha=0.6)
ax1.legend(loc='lower right', fontsize=FONT_SIZE_LABEL, frameon=True)

# --- Bottom Subplot: Validation Loss ---
ax2.plot(epochs, loss_cnn, color='#757575', label='CNN', linewidth=1.5)
ax2.plot(epochs, loss_resnet, color='#0D47A1', label='ResNet50', linestyle='--', linewidth=1.8)
ax2.plot(epochs, loss_densenet, color='#B71C1C', label='DenseNet169', linewidth=1.8)

ax2.set_title('Validation Loss', fontsize=FONT_SIZE_MAIN, fontweight='bold')
ax2.set_xlabel('Epoch', fontsize=FONT_SIZE_LABEL)
ax2.set_ylabel('Loss', fontsize=FONT_SIZE_LABEL)
ax2.set_ylim(0.0, 2.0)
ax2.grid(True, linestyle=':', alpha=0.6)

# === 4. 保存与展示 ===
plt.tight_layout()
# plt.savefig('resnet_comparison_v5.png', bbox_inches='tight') # 取消注释可保存
plt.show()