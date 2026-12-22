# 第一个Python程序：AI入门计算器
def main():
    """程序的主函数"""
    print("=" * 40)
    print("欢迎来到AI与Python的世界！")
    print("=" * 40)

    # 1. 基础计算
    print("\n--- 基础计算演示 ---")
    a = 15
    b = 3
    print(f"{a} + {b} = {a + b}")
    print(f"{a} × {b} = {a * b}")

    # 2. 用户交互
    print("\n--- 用户交互演示 ---")
    try:
        num1 = float(input("请输入第一个数字: "))
        num2 = float(input("请输入第二个数字: "))

        print(f"\n计算结果：")
        print(f"  和: {num1 + num2}")
        print(f"  差: {num1 - num2}")
        print(f"  积: {num1 * num2}")
        if num2 != 0:
            print(f"  商: {num1 / num2:.2f}")  # 保留两位小数
        else:
            print("  商: 除数不能为零！")
    except ValueError:
        print("请输入有效的数字！")

    # 3. 简单的AI概念引入
    print("\n--- AI概念小贴士 ---")
    concepts = ["神经网络", "机器学习", "深度学习", "计算机视觉"]
    print("本学期将接触的AI概念：")
    for i, concept in enumerate(concepts, 1):
        print(f"  {i}. {concept}")

    # 4. 环境验证
    print("\n--- 环境验证 ---")
    import sys
    print(f"Python版本: {sys.version.split()[0]}")
    print(f"运行平台: {sys.platform}")

    print("\n" + "=" * 40)
    print("第一个程序执行完成！")
    print("可以开始你的AI学习之旅了！")
    print("=" * 40)


# Python程序的入口点
if __name__ == "__main__":
    main()
