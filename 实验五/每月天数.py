month_tuple = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
def days(month):
    """
    >>> days(2)
    '2月:28天'
    >>> days(13)
    '输入有误，请重新输入'
    """
    if 1 <= month <= 12:
        return f"{month}月:{month_tuple[month - 1]}天"
    else:
        return "输入有误，请重新输入"
def main():
    while True:
        try:
            month = int(input("请输入月份(月份为零时结束):"))
            if month == 0:
                print("程序结束")
                break
            result = days(month)
            print(result)
        except ValueError:
            print("输入有误，请输入数字")
if __name__ == '__main__':
    import doctest
    main()
    doctest.testmod(verbose=True)
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")
