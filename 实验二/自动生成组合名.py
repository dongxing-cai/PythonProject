
if __name__ =='__main__':
    my_name = input("我的名字：")
    first_name = input("我第一个室友的名字：")
    second_name = input("我第二个室友的名字：")
    third_name = input("我第三个室友的名字：")
    str1=my_name[-1:-2:-1]
    str1+=first_name[-1:-2:-1]
    str1+=second_name[-1:-2:-1]
    str1+=third_name[-1:-2:-1]
    print(f"我的名字是：{my_name}")
    print(f"我第一个室友的名字是：{first_name}")
    print(f"我第二个室友的名字是：{second_name}")
    print(f"我第三个室友的名字是：{third_name}")
    print(f"我们宿舍的名字是：{str1}")
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")




