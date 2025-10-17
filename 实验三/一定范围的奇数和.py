if __name__=='__main__':
    N = int(input("请输入一个整数："))
    Sum=0
    for i in range(N,N+100):
        if i%2==1:
            Sum+=i
    print(f"{N}到{N+100}的所有奇数为：{Sum}")
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")
    