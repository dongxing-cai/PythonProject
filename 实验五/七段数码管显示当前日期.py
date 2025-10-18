import turtle
import datetime


def drawLine(draw):  # 绘制单段数码管
    turtle.pendown() if draw else turtle.penup()
    turtle.fd(40)
    turtle.right(90)


def drawDigit(digit):  # 根据数字绘制七段数码管
    # 七段数码管的绘制顺序：a, b, c, d, e, f, g
    drawLine(True) if digit in [2, 3, 4, 5, 6, 8, 9] else drawLine(False)  # a段
    drawLine(True) if digit in [0, 1, 3, 4, 5, 6, 7, 8, 9] else drawLine(False)  # b段
    drawLine(True) if digit in [0, 2, 3, 5, 6, 8, 9] else drawLine(False)  # c段
    drawLine(True) if digit in [0, 2, 6, 8] else drawLine(False)  # d段

    turtle.left(90)

    drawLine(True) if digit in [0, 4, 5, 6, 8, 9] else drawLine(False)  # e段
    drawLine(True) if digit in [0, 2, 3, 5, 6, 7, 8, 9] else drawLine(False)  # f段
    drawLine(True) if digit in [0, 1, 2, 3, 4, 7, 8, 9] else drawLine(False)  # g段

    turtle.left(180)
    turtle.penup()  # 为绘制后续数字确定位置
    turtle.fd(20)  # 为绘制后续数字确定位置


def drawDate(date_str):
    """绘制日期字符串"""
    separator_count = 0  # 计数器，用于跟踪分隔符类型
    separators = ["年", "月", "日"]  # 分隔符列表
    colors = ["red", "green", "blue"]  # 年、月、日的颜色

    # 绘制年、月数字和分隔符
    for char in date_str:
        if char.isdigit():
            turtle.color(colors[separator_count])
            drawDigit(int(char))
        elif char == '-':
            # 绘制中文分隔符（年、月）
            turtle.penup()
            turtle.fd(15)
            turtle.color(colors[separator_count])
            turtle.write(separators[separator_count], font=("宋体", 24, "normal"))
            turtle.fd(15)
            separator_count += 1

    # 在最后添加蓝色的"日"字
    turtle.penup()
    turtle.fd(15)
    turtle.color(colors[2])  # 使用蓝色
    turtle.write("日", font=("宋体", 24, "normal"))


def main():
    # 设置画布
    turtle.setup(1000, 500)
    turtle.speed(0)
    turtle.pensize(3)

    # 移动到起始位置
    turtle.penup()
    turtle.goto(-450, 0)
    turtle.pendown()

    # 获取当前日期
    today = datetime.datetime.now()
    date_str = today.strftime("%Y-%m-%d")
    print(f"当前日期: {date_str}")

    # 绘制日期
    drawDate(date_str)

    # 绘制标题
    turtle.penup()
    turtle.goto(-180, 120)
    turtle.color('purple')
    turtle.write("Python Turbo Graphics", font=("Arial", 20, "bold"))

    # 绘制签名
    turtle.penup()
    turtle.goto(200, -180)
    turtle.color('black')
    turtle.write("蔡东兴 2415304133", font=("宋体", 16, "normal"))

    turtle.hideturtle()
    turtle.done()


if __name__ == "__main__":
    main()