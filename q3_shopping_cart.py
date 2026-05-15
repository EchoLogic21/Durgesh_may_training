# Part A

def add_item(item, cart=[]):
    cart.append(item)
    return cart

print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", ["bread"]))
print(add_item("eggs"))


# Part B

def add_new(item, cart=None):

    if cart is None:
        cart = []

    cart.append(item)
    return cart

print("\nFixed Version")

print(add_new("apple"))
print(add_new("banana"))
print(add_new("milk", ["bread"]))
print(add_new("eggs"))


# Part C

def make_cart(name, discount=0):

    return {
        "name": name,
        "items": [],
        "discount": discount
    }


def add(cart, item, price, qty=1):

    cart["items"].append({
        "item": item,
        "price": price,
        "qty": qty
    })


def change(price, new_price):

    # tuple cannot be changed
    price[0] = new_price


def total(cart):

    bill = 0

    for i in cart["items"]:

        bill = bill + (i["price"] * i["qty"])

    final = bill - (bill * cart["discount"] / 100)

    return final


cart1 = make_cart("Durgesh", 10)
cart2 = make_cart("Rahul", 5)

add(cart1, "Shoes", 2000, 1)
add(cart1, "Shirt", 1000, 2)

add(cart2, "Watch", 3000, 1)

print("\nCart 1")
print(cart1)

print("Total:", total(cart1))

print("\nCart 2")
print(cart2)

print("Total:", total(cart2))


price = (500,)

try:
    change(price, 1000)

except TypeError:
    print("\nTuple cannot be changed")


# Answers

# discount=0 is safe because int is immutable
# cart=[] is dangerous because list is mutable

# rebinding means assigning a new object
# mutating means changing the same object

# mutable -> list, dict, set
# immutable -> tuple, str, int

# yes, changes reflect outside because lists are mutable
# function gets reference to same list