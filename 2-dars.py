# a=5
# b=8
# if a>b:
#     print("hello")
# else:
#     print ("SALOM")
# print("DILSHOD")


# a=5
# b=8
# if not a>b or b%2==0:
#     print("hello")
# else:
#     print ("SALOM")
# print("DILSHOD")

# temp=24
# if temp<0:
#     print("sovuq")
# elif temp<10:
#     print("salqin")
# elif temp<25:
#     print("Iliq")
# elif temp<40:
#     print ("isiq")
# else:
#     print ("anomal sovuq")


# a = int(input("bashoratga xush kelisiz va sonni kiriting va hayratlaning: ")) 
# if a == 1:
#     print("yilning 1-oyi qish faslining 1-oy yanvar")
# elif a == 2:
#     print("yilning 2-oyi qish faslining 2-oy fevral")
# elif a == 3:
#     print("yilning 3-oyi bahor faslining 1-oy mart")
# elif a == 4:
#     print("yilning 4-oyi bahor faslining 2-oy aprel")
# elif a == 5:
#     print("yilning 5-oyi bahor faslining 3-oy may")
# elif a == 6:
#     print("yilning 6-oyi yoz faslining 1-oy iyun")
# elif a == 7:
#     print("yilning 7-oyi yoz faslining 2-oy iyul")
# elif a == 8:
#     print("yilning 8-oyi yoz faslining 3-oy avgust")
# elif a == 9:
#     print("yilning 9-oyi kuz faslining 1-oy sentabr")
# elif a == 10:
#     print("yilning 10-oyi kuz faslining 2-oy oktabr")
# elif a == 11:
#     print("yilning 11-oyi kuz faslining 3-oy noyabr")
# elif a == 12:
#     print("yilning 12-oyi qish faslining 3-oy dekabr")
# else:
#     print("sonni kallezi ishlatib kiriting")


# ochko = float(input("Imtihon balingizni kiriting: "))
# if ochko < 0 or ochko > 100:
#     print("Xato ochko")
# elif ochko >= 60:
#     print("hayotizdegi birinchi muvaffaqiyatingiz bilan tabriklayman")
# elif ochko <58 or ochko >59:
#     print("afsuski 1 ball yetmadi")
# else:
#     print("otomadingiz xaxaxaxaxax))")


# a=65
# while a>=1:
#     print(a, end=" ")
#     a-=5

# for i in range(10):
#     print(i, end=" ")

# for i in range(10, 100):
#     print(i, end=" ")

# for i in range(10, 100, 5):
#     print(i, end=" ")

# for i in range(100, 10, -10):
#     print(i, end=" ")


# for i in range(100):
#     if i%3==0:
#         print(i, end=" ")
#     print(" . ", end="")




# for i in range(1,10):  
#     print(str(i)*i)


# for i in range(6,0,-1):  
#     print("*"*i)




# for i in range(1, 6):  
#     print("* " * i)

# for i in range(4, 0, -1):
#     print("* " * i)

import turtle
turtle.pensize(5)
turtle.pencolor("black")
# turtle.forward(100)
# turtle.left(90)
# turtle.forward(200)
for i in range(10,1000,10):
    turtle.forward(i)
    turtle.left(90)
turtle.done()