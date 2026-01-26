import turtle
import math
import random

# ------------------ Config ------------------
screen = turtle.Screen()
screen.title("Girasol realista (Turtle)")
screen.bgcolor("white")
screen.setup(width=900, height=900)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.pensize(1)

def move_to(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

def dot(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(size, color)

# ------------------ Petal ------------------
def petal(radius=60, angle=70, color="gold"):
    t.color(color)
    t.begin_fill()
    t.circle(radius, angle)
    t.left(180 - angle)
    t.circle(radius, angle)
    t.left(180 - angle)
    t.end_fill()

def draw_petals(n=48, inner=False):
    # dos capas: externa más grande, interna un poco más corta y anaranjada
    if inner:
        size_r = 48
        col = "#f4a300"  # naranja
        step = 360 / n
        offset = step / 2
    else:
        size_r = 62
        col = "gold"
        step = 360 / n
        offset = 0

    move_to(0, -20)
    t.setheading(90 + offset)
    for _ in range(n):
        petal(radius=size_r, angle=70, color=col)
        t.right(step)

# ------------------ Center + seeds ------------------
def draw_disk(r=75, color="#5a3a1a"):
    move_to(0, -r)
    t.setheading(0)
    t.color(color)
    t.begin_fill()
    t.circle(r)
    t.end_fill()

def seeds_spiral(n=900, c=2.4, r_limit=72):
    golden_angle = math.radians(137.50776405)
    for i in range(n):
        r = c * math.sqrt(i)
        if r > r_limit:
            continue
        a = i * golden_angle
        x = r * math.cos(a)
        y = r * math.sin(a)

        # tamaño y tono ligeramente variable para que se vea más natural
        size = max(2, 5 - (r / r_limit) * 3)
        if random.random() < 0.12:
            color = "#3a2416"
        else:
            color = "#24140e"
        dot(x, y, size, color)

    # brillo sutil
    dot(14, 14, 28, "#ffffff")
    t.penup(); t.goto(14, 14); t.pendown()
    # hacemos el brillo transparente “a ojo” con un punto pequeño encima
    dot(14, 14, 26, "#f7f7f7")

# ------------------ Stem + leaves ------------------
def draw_stem():
    t.color("#2e8b57")
    t.pensize(18)
    move_to(0, -150)
    t.setheading(270)

    # tallo con leve curva
    for i in range(120):
        t.forward(2)
        t.right(0.2 if i < 60 else -0.15)

    t.pensize(1)

def leaf(scale=1.0, color="#2e8b57"):
    t.color(color)
    t.begin_fill()
    t.circle(90 * scale, 60)
    t.left(120)
    t.circle(90 * scale, 60)
    t.left(120)
    t.end_fill()

def draw_leaves():
    # hoja izquierda
    move_to(-10, -270)
    t.setheading(210)
    leaf(scale=1.05, color="#2f9d57")

    # hoja derecha
    move_to(10, -250)
    t.setheading(-25)
    leaf(scale=0.95, color="#2e8b57")

# ------------------ Draw sunflower ------------------
random.seed(1)

draw_petals(n=52, inner=False)
draw_petals(n=36, inner=True)

draw_disk(r=75, color="#5a3a1a")
seeds_spiral(n=1000, c=2.35, r_limit=72)

draw_stem()
draw_leaves()

# firma
t.color("gray")
t.penup()
t.goto(-280, 360)
t.pendown()
t.write("Girasol realista (Turtle)", font=("Arial", 14, "normal"))

turtle.done()

