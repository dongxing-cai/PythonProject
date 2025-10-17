import doctest
def gcd(a, b, ):#求最大公约数
        if a==0 and b!=0:
            return abs(b)
        if a!=0 and b==0:
            return abs(a)
        if a==0 and b==0:
            return None
        r=a%b
        while r:
            a=b
            b=r
            r=a%b
        return b
def lcm(a,b):
        """
        >>> lcm(0,0)
        0
        >>> lcm(0,10)
        0
        >>> lcm(10,20)
        20

        """
        if a==0 and b==0:
            return 0
        return abs(a*b)//gcd(a,b)
if __name__ == '__main__':
    doctest.testmod(verbose=True)
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")
