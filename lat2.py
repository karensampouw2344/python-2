import turtle

# Setup layar
screen = turtle.Screen()
screen.title("Love Heart")
screen.bgcolor("black")

# Setup turtle
t = turtle.Turtle()
t.speed(2)
t.color("red", "pink")  # garis merah, isi pink

# Mulai gambar hati
t.begin_fill()
t.left(50)
t.forward(133)
t.circle(50, 200)
t.right(140)
t.circle(50, 200)
t.forward(133)
t.end_fill()

# Selesai
t.hideturtle()
turtle.done()



