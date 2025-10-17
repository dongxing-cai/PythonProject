if __name__=='__main__':
   num=int(input("请输入货币类型：1.人民币，2.美元"))
   num1=float(input("请输入数额："))
   if num==1:
       print(f"{num1}￥可以兑换{int(num1/6.9)}$")
   if num==2:
       print(f"{num1}$可以兑换{num1*6.9}￥")
print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")
