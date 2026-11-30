""" number=(int(input="enter the number"))
if number %2==0:
    print("number is even")
else:
    print("number is odd")    


age=(int(input("enter your age")))
if age>0:
    if age>=18:
       print("you are eligible to vote")
    else:
     print (" you are not eligible to vote")
else:
 print("age should be positive digit")






 


mark=int(input("enter your marks"))
if mark>=95:
   print("A+")
elif mark>=90:
     print("A") 
else:
     print("Fail")


     """
"""

a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
print("1.Addition\n2.subtraction\n3.mutilication\n4.divison")
choice=int(input("enter your choice(1,2,3,4,):"))
if choice==1:
    print(f"{a}+{b})= {a+b})
if choice==2:
    print(f"{a}+{b})= {a+b})
    

         
     
"number"("2,3,4,5)
for n in "number"
if n %2=0
print(n)





age=int(input("Enter your age"))
if age >0:
   if age >=18:
      print ("You are eligible to vote")
   else:
      print("You are not eligible to vote")
else:
    print ("Enter a positive digit")

    """
"""
print("hello dev")
"""
"""
age=int(input("enter your age"))
if age >=18:
    pass
else:
    print("You are not eligible to vote") 
    
    """
"""
numbers=[234,5,6,7,8,910,11,12,13,141,14,15,16,161,17,1,19,20]
for i in numbers:
    if i > 1:
        for j in range(2,i):
                if i%j == 0:
                    print("i")
                    break
"""
"""
n = int(input("Enter a number:"))

if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print(n, "is not a prime number")
            break
    else:
        print(n, "is a prime number")
else:
    print(n, "is not a prime number")

"""



"""


numbers=[5,3,8,4,2]
n=len(numbers)
for i in range(n):
    for j in range(0,n-1-1):
        if numbers[j]>numbers[j+1]:
            numbers[j],numbers[j+1]=numbers[j+1],numbers[j]
"""

"""

numbers = []

n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

start = min(numbers)
end = max(numbers)

missing = []

for i in range(start, end + 1):
    if i not in numbers:
        missing.append(i)

print("Missing numbers:", missing)"""

"""

def numbers(n):
    if n == 0:
        return

    numbers(n - 1)
    print(n)

numbers(5)
"""
"""
square = lambda x: x * x

print(square(5))"""
"""
cube = lambda x: x * x * x

print(cube(3))
"""
"""


sub = lambda a, b: a - b

print(sub(20, 10))

"""


"""

div = lambda a, b: a / b

print(div(20, 5))
"""
"""
students = [("Anu", 85), ("John", 70), ("Sam", 95)]

result = sorted(students, key=lambda x: x[1])

print(result)
"""
"""
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)


"""
"""

numbers = [10, 20, 30]

numbers.extend([40, 50])

print(numbers)

"""
"""
numbers = [10, 20, 30]

numbers.insert(1, 15)

print(numbers)"""


"""numbers = [10, 20, 30, 40]

numbers.pop()

print(numbers)"""



"""numbers = [5, 2, 8, 1, 9]

numbers.sort()

print(numbers)"""




"""numbers = [10, 20, 30, 40, 50]

print(len(numbers))"""




"""numbers = [10, 5, 30, 2, 20]

print(min(numbers))"""




"""numbers = [10, 5, 30, 2, 20]

print(max(numbers))"""
"""
numbers = [10, 20, 30]

# 1. append()
numbers.append(40)
print("After append:", numbers)

# 2. extend()
numbers.extend([50, 60])
print("After extend:", numbers)

# 3. insert()
numbers.insert(1, 15)
print("After insert:", numbers)

# 4. pop()
numbers.pop()
print("After pop:", numbers)

# 5. sort()
numbers.sort()
print("After sort:", numbers)

# 6. len()
print("Length:", len(numbers))

# 7. min()
print("Minimum:", min(numbers))

# 8. max()
print("Maximum:", max(numbers))
"""

"""name = "ashlin"
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())
print(name.strip())"""



"""def my_dec(fun):
    def wrapper(a,b):
        if b>0:
            fun(a,b)
        else:
            print("Denominator should be greater than zero")
    return wrapper      

@my_dec
def divide(a,b):
    print(a/b)

divide(23,2)"""










