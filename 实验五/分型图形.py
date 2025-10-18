import turtle

def draw_tree(size, n):
    """绘制递归树"""
    if n == 0:
        turtle.fd(size)
        turtle.backward(size)
        return

    turtle.fd(size)
    turtle.left(45)
    draw_tree(size * 0.6, n - 1)
    turtle.right(90)
    draw_tree(size * 0.6, n - 1)
    turtle.left(45)
    turtle.backward(size)

def draw_signature():
    """绘制姓名学号"""
    turtle.penup()
    turtle.goto(180, -250)
    turtle.pencolor("darkblue")
    turtle.write("蔡东兴 2415304133", font=("Arial", 14, "bold"))

def main():
    # 设置画布
    turtle.setup(900, 700)
    turtle.speed(0)
    turtle.bgcolor("white")

    # 绘制递归树 - 调整到中间位置
    turtle.penup()
    turtle.goto(0, -200)  # 调整到画布水平中央，垂直偏下位置
    turtle.pendown()
    turtle.pensize(2)
    turtle.color("darkgreen")
    turtle.left(90)  # 让树向上生长
    draw_tree(80, 5)

    # 绘制签名
    draw_signature()

    turtle.hideturtle()
    turtle.done()

if __name__ == "__main__":
    main()