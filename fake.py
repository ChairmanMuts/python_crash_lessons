import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(2)

radius = 150

def draw_globe(offset):
    t.clear()
    
    # Draw Earth
    t.penup()
    t.goto(0, -radius)
    t.color("blue")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()
    
    # Draw longitude lines (fake rotation)
    t.color("white")
    
    for i in range(-80, 81, 20):
        t.penup()
        for y in range(-radius, radius, 5):
            x = i * math.cos(math.radians(offset + y))
            
            if x**2 + y**2 <= radius**2:
                t.goto(x, y)
                t.pendown()
            else:
                t.penup()

# Animation loop
angle = 0
while True:
    draw_globe(angle)
    angle += 5
    screen.update()