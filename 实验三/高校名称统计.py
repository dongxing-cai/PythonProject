if __name__=='__main__':
    ls = ["综合", "理工", "综合", "综合", "综合", "综合", "综合", "综合", "综合", "综合", "师范", "理工", "综合",
          "理工", "综合", "综合", "综合", "综合", "综合", "理工", "理工", "理工", "理工", "师范", "综合", "农林",
           "理工", "综合", "理工","理工", "理工", "综合", "理工", "综合", "综合", "理工", "农林", "民族", "军事"]
    Str=[]
    def isExit(n,m):  #用于判断判断列表中是否存在元素m
        for j in n:
            if j==m:
               return False
        return True
    for i in range(len(ls)):
        if isExit(Str,ls[i]):
            Str.append(ls[i])
    cou=0
    for i in Str:
        for j in ls:
            if i==j:
                cou+=1

        print(f"{i}:{cou}")
        cou=0

print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")