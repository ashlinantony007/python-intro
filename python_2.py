"""student={"name":"ashlin","age":18,"hobbies":["cycling"],"place":"kochi"}




print(student["place"])



a=50
b=100

sum=a+b
subtraction=a-b
multiplication=a*b
division=a/b
floordivision=a//b
exponential=a**b
print(sum,subtraction,multiplication,division,floordivision,exponential)


print(a==b,a!=b,a<b,a>b,a>=b,a<=b)
"""
"""
student={"name":"ashlin","age":18,"hobbies":"cycling"}
print(student["name"])

"""

"""
number=[2,3,4,5,6,7]
for num in number:
    if num%2==0:
       print(num)
       """
"""

words=["Apple","Banana","Orange","Kiwi","cherry","Avacado"]
for word in words:
    if word[0] in "AEIOUaeiou":
       print(word)

"""


""" this is a test command"""




"""

numbers=[12,6,2,78,1,9,4]


result=0


for n in numbers:
    result+=n
print(result)"""
"""numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = [num for num in numbers if num % 2 == 0]
odd=[num for num in numbers if num % 2 != 0]

print(even)
print(odd)"""
from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class GooglePay(Payment):

    def pay(self, amount):
        print("Paid using Google Pay:", amount)


class CreditCard(Payment):

    def pay(self, amount):
        print("Paid using Credit Card:", amount)


p1 = GooglePay()
p2 = CreditCard()

p1.pay(1000)
p2.pay(2000)



