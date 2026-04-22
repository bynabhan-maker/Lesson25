num1 = [1,2,3]
num2 = [4,5,6]
result = map(lambda x,y : x+y, num1, num2)
print("Addition of 2 lists")
print(list(result))

num3 = [1,2,3,4,5]
def square(n):
    return n*n
square1 = list(map(square, num3))
print("Square of numbers in list")
print(square1)