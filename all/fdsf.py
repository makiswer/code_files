import turtle

def triangle(side):

 for i in range(3):

    l = side if i % 2 == 0 else side

    turtle.forward(l)

    turtle.left(60)

triangle(100, 50)