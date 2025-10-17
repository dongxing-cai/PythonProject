import math

if __name__ == '__main__':
# date = input("请按以下格式输入年份：nnnn/yy/rr/hh/ff/ss")
#     year = int(date.split("/")[0])
#     month = date.split("/")[1]
#     day = date.split("/")[2]
#     hour = date.split("/")[3]
#     minute = date.split("/")[4]
#     second = date.split("/")[5]
#     print(f"{year}年{month}月{day}日{hour}时{minute}分{second}秒,", end=" ")
#     if (year % 4 == 0 | year % 400 == 0) & year % 100 != 0:
#         print("闰年")
#     else:
#         print("非闰年")
# print("班级： 软工一班")
# print("姓名： 蔡东兴")
# print("学号： 2415304133")

# 输入半径
# 计算面积和周长
# ********End**********

    Str = input()
    Str = Str.split(',')
    weight = float(Str[1])
    height = float(Str[0])
    # 计算 BMI
    bmi = weight / (height ** 2)
    print(bmi)
    # 国际和国内分类初始化
    who, nat = "", ""

    # 国际标准分类判断
    if weight <= 0 or height <= 0:
        print("身高和体重必须是大于零的数")
    else:
        if bmi < 18.5:
            who = "偏瘦"
        elif 18.5 <= bmi < 25:
            who = "正常"
        elif 25 <= bmi < 30:
            who = "偏胖"
        else:
            who = "肥胖"

        # 国内标准分类判断
        if bmi < 18.5:
            nat = "偏瘦"
        elif 18.5 <= bmi < 24:
            nat = "正常"
        elif 24 <= bmi < 28:
            nat = "偏胖"
        else:
            nat = "肥胖"

    # 输出结果
    print(f'BMI指标为{bmi:.2d}：国际{who},国内{nat}')