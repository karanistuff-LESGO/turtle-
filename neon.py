import turtle 
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("neon mandala")

board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()

colors = ["#FF00FF", "#00FFFF", "#FFFF00", "#FF0000", "#00FF00", "#0000FF"]
for i in range(80):
    board.width(2)
    board.forward(i * 10)
    board.right(144)

board.penup()
board.goto(0, -60)
board.setheading(90)
board.pendown()
board.color("gold","yellow")
board.begin_fill()
for i in range(5):
    board.forward(120)
    board.right(144)
board.end_fill()

board.penup()
board.goto(0, -30)
board.pendown()
petal_color = ["#FF69B4", "#FF1493", "#DB7093", "#C71585", "#FFB6C1"]
for i in range(36):
    board.color(petal_color[i % len(petal_color)])
    board.color(petal_color[(i + 2 ) % len(petal_color)])
    board.begin_fill()
    board.forward(120)
    board.right(144)
    board.forward(120)
    board.right(144)
board.end_fill()
    
turtle.done()