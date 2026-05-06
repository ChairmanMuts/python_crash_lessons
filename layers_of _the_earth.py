import turtle

t = turtle.Turtle()
t.hideturtle()
t.speed(10)
turtle.bgcolor("black")

for r, c in [(150, "blue"), (100, "orange"), (50, "red")]:
    t.penup()
    t.goto(0, -r)
    t.pendown()
    t.color(c)
    t.begin_fill()
    t.circle(r)
    t.end_fill()

t.penup()
t.color("white")

t.goto(0, 160)
t.write("Crust", align="center", font=("Arial", 12, "bold"))

t.goto(0, 110)
t.write("Mantle", align="center", font=("Arial", 12, "bold"))

t.goto(0, 60)
t.write("Outer Core", align="center", font=("Arial", 12, "bold"))

t.goto(0, 10)
t.write("Inner Core", align="center", font=("Arial", 12, "bold"))

turtle.done()