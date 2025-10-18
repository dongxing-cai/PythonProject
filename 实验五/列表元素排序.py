import random
def main():
    my_list = list(random.sample(range(10,100),20))
    print(f"排序前:{my_list}")
    my_list[:10] = sorted(my_list[:10])  # 前10个升序
    my_list[10:] = sorted(my_list[10:], reverse=True)  # 后10个降序
    print(f"排序后:{my_list}")
if __name__=='__main__':
    main()
    print("班级： 软工一班")
    print("姓名： 蔡东兴")
    print("学号： 2415304133")