import doctest

def Sum(n):
    """
    >>> Sum(1)
    1
    >>> Sum(5)
    225
    >>> Sum(0)
    None
    """

    if n <= 0:
        return None
    num = 0
    for i in range(1, n + 1):
        num += i ** 3
    return num


if __name__=='__main__':
    doctest.testmod(verbose=True)
    n=int(input("请输入一个正整数:"))
    if n<=0:
        print("无法计算")
    else:
        print(f"从1到{n}先立方再求和为{Sum(n)}")
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")