import turtle as t

if __name__ == "__main__":

    def Init():
        t.setup(650, 650, 200, 200)
        t.penup()
        t.fd(-150)
        t.pendown()
        t.speed(2)


    def drawStar(n):
        t.begin_fill()
        t.pencolor(1, 0, 0)
        for _ in range(5):
            t.fillcolor(1, 0, 0)
            t.forward(n)
            t.left(72)
            t.forward(n)
            t.right(144)
        t.end_fill()

Init()
drawStar(100)
t.hideturtle()
t.done()
print("班级： 软工一班")
print("姓名： 蔡东兴")
print("学号： 2415304133")
