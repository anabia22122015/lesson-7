x = 5

if (type(x)is int):
    print("true")

else:
    print("false")


x = 5.5

if (type(x)is not float):
    print("true")


x = 20

y = 20

if (x is y):

    print("x & y SAME identity")


y = 30

if (x is not y):
    print("x and y have DIFFRENT identity")