# 用户注册登录小程序（控制台版）
# 功能：注册账号、登录账号、退出程序
# 注意：所有数据保存在内存中，程序关闭后数据会丢失

# 使用字典来存储用户信息，键是用户名，值是密码
users = {}

# 主循环，让程序可以持续运行
while True:
    # 打印菜单
    print("\n====== 用户注册登录小程序 ======")
    print("1. 注册账号")
    print("2. 登录账号")
    print("3. 退出程序")
    print("================================")

    # 获取用户的选择
    choice = input("请输入选项 (1/2/3): ").strip()

    if choice == "1":
        # ---------- 注册功能 ----------
        username = input("请输入要注册的用户名: ").strip()
        # 检查用户名是否为空
        if not username:
            print("错误: 用户名不能为空！")
            continue  # 跳过本次循环，重新显示菜单
        # 检查用户名是否已存在
        if username in users:
            print("错误: 该用户名已被注册，请换一个！")
            continue
        # 输入密码（为了简单，不做隐藏显示）
        password = input("请输入密码: ").strip()
        if not password:
            print("错误: 密码不能为空！")
            continue
        # 将用户名和密码存入字典
        users[username] = password
        print(f"注册成功！欢迎你，{username}！")

    elif choice == "2":
        # ---------- 登录功能 ----------
        username = input("请输入用户名: ").strip()
        password = input("请输入密码: ").strip()
        # 检查用户名是否存在，并且密码是否匹配
        if username in users and users[username] == password:
            print(f"登录成功！欢迎回来，{username}！")
        else:
            print("登录失败: 用户名或密码错误！")

    elif choice == "3":
        # ---------- 退出功能 ----------
        print("感谢使用，再见！")
        break  # 跳出主循环，程序结束

    else:
        # 处理无效选项
        print("无效选项，请输入 1、2 或 3。")
