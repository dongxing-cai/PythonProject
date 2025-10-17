if __name__ == '__main__':
    def gcd(a, b):

        while b != 0:
            a, b = b, a % b
        return abs(a)  # 返回绝对值确保结果为正
print(gcd(8, 12))
print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")
