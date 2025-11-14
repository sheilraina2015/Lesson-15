import turtle

screen = turtle.Screen()
screen.bgcolor("darkblue")

pen = turtle.Turtle()
pen.speed(5) 
pen.color("black")

pen.penup()
pen.goto(-100, -100)
pen.pendown()
pen.fillcolor("khaki2")
pen.begin_fill()
for _ in range(4):
    pen.forward(200)
    pen.left(90)
pen.end_fill()

pen.penup()
pen.goto(-100, 100)
pen.pendown()
pen.fillcolor("maroon")
pen.begin_fill()
pen.left(45)
pen.forward(141.42)
pen.right(90)
pen.forward(141.42)
pen.left(45)
pen.end_fill()

pen.penup()
pen.goto(-30, -100)
pen.pendown()
pen.fillcolor("darkred")
pen.begin_fill()
for _ in range(2):
    pen.forward(60)
    pen.left(90)
    pen.forward(80)
    pen.left(90)
pen.end_fill()

pen.penup()
pen.goto(20, 20)
pen.pendown()
pen.fillcolor("skyblue")
pen.begin_fill()
for _ in range(4):
    pen.forward(40)
    pen.left(90)
pen.end_fill()

turtle.done()

