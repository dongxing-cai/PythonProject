if __name__ == '__main__':

    str1 = input("请输入明文：")
    str2 = ""
    for p in str1:
        if ord("a") <= ord(p) & ord(p) <= ord("z"):
            str2 += chr(ord("a") + (ord(p) - ord("a") + 3) % 26)
        elif ord("A") <= ord(p) & ord(p) <= ord("Z"):
            str2 += chr(ord("A") + (ord(p) - ord("A") + 3) % 26)

        else:
            str2 += p
    print(str2)


print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")
