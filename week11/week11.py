#ex1
from unittest import result


# def  fizz_buzz(n):
#     for i in range(1, n+1):
#         if i % 3 == 0 and i % 5 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
# fizz_buzz(16)

#ex2

# def digit_sum(n):
#     total = 0
#     while n > 0:
#         print(n)
#        total = total + n % 10
#
#         return total
#
# print(digit_sum(1234))



#ex3


# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
#
# print(alternate_case("Hello World"))


#ex4

# import turtle
#
# def draw_polygon(t, sides, length):
#     for i in range (sides):
#         t.forward(length)
#         t.left(360 / sides)
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(3)
# colors = ["red", "yellow", "blue"]
#
# for i in range (3):
#     t.penup()
#     t.goto(-150 +i * 120, -30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t, i + 3, 60)
#
#     wn.exitonclick()


#ex5
# import turtle
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range (4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
#
#
# t.penup()
# t.goto(-165, -25)
# t.pendown()
# colors = ["red", "blue", "red", "blue", "red"]
#
#
# for i in range(5):
#     filled_square(t, 50, colors[i])
#     t.penup()
#     t.forward(70)
#     t.pendown()
# wn.mainloop()
#
# wn.exitonclick()

#ex6
# import turtle
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(2)
# def draw_square(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# for i in range(12):
#     draw_square(t, 80)
#     t.left(30)
# wn.mainloop()
# wn.exitonclick()
#

#ex7

# import turtle
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.speed(0)
#
# def draw_square(t, size, is_filled):
#     if is_filled:
#         t.fillcolor("black")
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if is_filled:
#         t.end_fill()
#
# size = 40
# start_x = -120
# start_y= -120
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(start_x, start_y)
#         t.pendown()
#
#         if (row + col) % 2 == 0:
#             draw_square(t, size, True)
#         else:
#             draw_square(t, size, False)
#
# wn.mainloop()
# wn.exitonclick()









