import numpy as np
import matplotlib.pyplot as plt

# 让 matplotlib 正常显示中文（避免中文变成方块）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 创建一个简单的神经网络模拟数据
print("生成模拟的神经网络训练数据...")
x = np.linspace(0, 10, 100)  # 100个点
y = np.sin(x) + np.random.normal(0, 0.1, 100)  # 带噪声的正弦波

# 简单的线性拟合（模拟机器学习）
coefficients = np.polyfit(x, y, 3)  # 3次多项式拟合
poly = np.poly1d(coefficients)
y_fit = poly(x)

# 绘制结果
plt.figure(figsize=(10, 6))
plt.scatter(x, y, alpha=0.5, label='原始数据 (带噪声)')
plt.plot(x, y_fit, 'r-', linewidth=2, label='AI拟合曲线')
plt.xlabel('训练步数')
plt.ylabel('准确率')
plt.title('模拟：神经网络训练过程')
plt.legend()
plt.grid(True)
plt.savefig('first_ai_plot.png')  # 保存图片
plt.show()

print(f"拟合多项式: {poly}")
print("图像已保存为 'first_ai_plot.png'")
print("恭喜！你已经完成了第一个AI相关的数据处理！")
