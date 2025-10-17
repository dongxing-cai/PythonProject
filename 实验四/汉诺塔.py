import doctest
def move(n, A, B, C):
    """
    >>> move(1, 'A', 'B', 'C')
    A -> C

    >>> move(2, 'A', 'B', 'C')
    A -> B
    A -> C
    B -> C

    >>> move(3, 'A', 'B', 'C')
    A -> C
    A -> B
    C -> B
    A -> C
    B -> A
    B -> C
    A -> C
    """
    if n == 1:
        print(f"{A} -> {C}")
    else:
        move(n - 1, A, C, B)  # 将n-1个从A移到B
        print(f"{A} -> {C}")  # 将最后一个从A移到C
        move(n - 1, B, A, C)  # 将n-1个从B移到C
if __name__=='__main__':
    print("="*50)
    n = int(input("请输入圆盘数量:"))
    print(f"圆盘数量:{n}  A: 起始柱子 B: 辅助柱子 C: 目标柱子")
    move(n,'A', 'B', 'C')
    print("="*50)
    doctest.testmod(verbose=True)
    print("="*50)
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")