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
"""from abc import ABC, abstractmethod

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



"""


"""Restaurant Billing System
Modules: 1) Menu  2) Customer Ordering  3) Billing  4) Daily Sales
"""

# ---------------- Module 1: Menu ----------------
# NOTE: only 104 and 105 were given in the question.
# Items 101-103 are placeholders - replace them with your actual menu.
menu = {
    101: ("Tea", 20),
    102: ("Sandwich", 60),
    103: ("Pasta", 100),
    104: ("Burger", 80),
    105: ("Pizza", 120),
}

DISCOUNT_LIMIT = 500
DISCOUNT_RATE = 0.10

all_orders = []  # final amount of every completed bill (for Module 4)


def display_menu():
    print("\n" + "=" * 32)
    print(f"{'MENU':^32}")
    print("=" * 32)
    print(f"{'Code':<6}{'Item':<14}{'Price':>10}")
    print("-" * 32)
    for code, (name, price) in menu.items():
        print(f"{code:<6}{name:<14}{'Rs.' + str(price):>10}")
    print("=" * 32)


# ---------------- Module 2: Customer Ordering ----------------
def take_order():
    """Returns (customer_name, order_dict) where order_dict = {code: qty}."""
    name = ""
    while not name:
        name = input("\nEnter customer name: ").strip()
        if not name:
            print("Name cannot be empty.")

    display_menu()
    order = {}

    while True:
        entry = input("\nEnter item code (or 0 to finish): ").strip()

        if entry == "0":
            if not order:
                print("You have not selected any item yet.")
                continue
            break

        try:
            code = int(entry)
        except ValueError:
            print("Invalid input! Please enter a numeric item code.")
            continue

        if code not in menu:
            print(f"Invalid item code {code}! Please choose from the menu.")
            continue

        try:
            qty = int(input(f"Enter quantity for {menu[code][0]}: "))
        except ValueError:
            print("Invalid quantity! Please enter a whole number.")
            continue

        if qty <= 0:
            print("Quantity must be at least 1.")
            continue

        order[code] = order.get(code, 0) + qty
        print(f"Added {qty} x {menu[code][0]}")

    return name, order


# ---------------- Module 3: Billing ----------------
def generate_bill(name, order):
    subtotal = 0
    print("\n" + "=" * 46)
    print(f"{'FINAL BILL':^46}")
    print("=" * 46)
    print(f"Customer: {name}")
    print("-" * 46)
    print(f"{'Item':<14}{'Qty':>5}{'Price':>10}{'Total':>14}")
    print("-" * 46)

    for code, qty in order.items():
        item_name, price = menu[code]
        item_total = price * qty
        subtotal += item_total
        print(f"{item_name:<14}{qty:>5}{'Rs.' + str(price):>10}{'Rs.' + str(item_total):>14}")

    discount = subtotal * DISCOUNT_RATE if subtotal > DISCOUNT_LIMIT else 0
    final_amount = subtotal - discount

    print("-" * 46)
    print(f"{'Subtotal:':<29}{'Rs.' + format(subtotal, '.2f'):>17}")
    print(f"{'Discount:':<29}{'Rs.' + format(discount, '.2f'):>17}")
    print(f"{'Final Amount:':<29}{'Rs.' + format(final_amount, '.2f'):>17}")
    print("=" * 46)
    print("Thank you! Visit again.")

    return final_amount


# ---------------- Module 4: Daily Sales ----------------
def show_daily_sales():
    print("\n" + "=" * 36)
    print(f"{'DAILY SALES REPORT':^36}")
    print("=" * 36)

    total_orders = len(all_orders)
    total_sales = sum(all_orders)
    avg = total_sales / total_orders if total_orders else 0
    top_code = max(menu, key=lambda c: menu[c][1])
    top_name, top_price = menu[top_code]

    print(f"Total orders          : {total_orders}")
    print(f"Total sales           : Rs.{total_sales:.2f}")
    print(f"Most expensive item   : {top_name} (Rs.{top_price})")
    print(f"Average order value   : Rs.{avg:.2f}")
    print("=" * 36)


# ---------------- Main program ----------------
def main():
    print("Welcome to the Restaurant Billing System")
    while True:
        print("\n1. New Order")
        print("2. Daily Sales Report")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name, order = take_order()
            final_amount = generate_bill(name, order)
            all_orders.append(final_amount)
        elif choice == "2":
            show_daily_sales()
        elif choice == "3":
            show_daily_sales()
            print("Shop closed. Goodbye!")
            break
        else:
            print("Invalid choice! Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()






    