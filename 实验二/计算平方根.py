from math import sqrt
if __name__=='__main__':
    num = int(input("请输入一个整数"))
    print("{0}的平方根，保留小数点后3位为:{1:+>30.4}".format(num,pow(num,0.5)))
    print(f"{num}的平方根，保留小数点后3位为:{pow(num,0.5):+>30.4}")
print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")