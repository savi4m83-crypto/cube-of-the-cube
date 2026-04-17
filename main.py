# Define a function to find a cube and define another function which let execute the cube
#  function if the number is divisible by 3


def cube(number):
    print(number**3)
def exucute(number):
    if number%3==0:
        cube(number)







number=int(input("Enter your number"))
exucute(number)
