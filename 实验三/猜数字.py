if __name__=='__main__':
    import random
    T= random.randint(0, 9)
    num2=int(input("请输入0~9中的一个数字"))
    num3=0
    while num2!=T:
        if num2>T:
            print("遗憾，太大了")
            num2 = int(input("请输入0~9中的一个数字"))
            num3+=1
        if num2<T:
            print("遗憾，太小了")
            num2 = int(input("请输入0~9中的一个数字"))
            num3+=1
    num3+=1
    print(f"预测 {num3} 次，你猜中了")
print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")
