import datetime
from abc import ABC, abstractmethod


class Market(ABC):
    def __init__(self, title, brand, price, quality):
        self.title = title
        self.brand = brand
        self.quality = quality
        self.__price = price
        self.time = datetime.datetime.now()

    def get_price(self):
        return self.__price

    def __str__(self):
        return (
            f"{self.title}  | Brand: {self.brand} | Quality: {self.quality} | "
            f"Price: {self.get_price()}$ | Added: {self.time.strftime('%d.%m.%Y %H:%M:%S')}"
        )

    @abstractmethod
    def access(self):
        pass


class Saler(Market):
    def __init__(self, title, brand, price, quality):
        super().__init__(title, brand, price, quality)

    def access(self):
        return f"Saler added → {self.title}"


class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = []

    def buy(self, catalog, product_name):
        for obj in catalog.things:
            if obj.title == product_name:
                self.cart.append(obj)
                catalog.things.remove(obj)
                print(f"{self.name} bought {product_name} for {obj.get_price()}$")
                return
        print(f"{product_name} is not available!")

    def show_cart(self):
        if not self.cart:
            print("Your cart is empty.")
            return
        for item in self.cart:
            print(item)


class Catalog:
    def __init__(self):
        self.things = []

    def add_item(self, obj):
        if isinstance(obj, Market):
            self.things.append(obj)
            print(f"Added to market: {obj.title}")
        else:
            print("Error: Only Market items allowed.")

    def show_items(self):
        if not self.things:
            print("Market is empty!")
            return
        for obj in self.things:
            print(obj)

    def search_item(self, title):
        for obj in self.things:
            if obj.title == title:
                return obj
        return None


def start_market():
    catalog = Catalog()
    customer = Customer("Customer")

    while True:
        print("""
1 - Show all items  
2 - Saler: Add item  
3 - Customer: Buy item  
4 - Customer: Show purchased items  
0 - Exit""")

        choice = input("Choose: ")

        if choice == "0":
            print("Thanks for using Market App!")
            break

        elif choice == "1":
            catalog.show_items()

        elif choice == "2":
            print("Add new product:")
            title = input("Title: ")
            brand = input("Brand: ")
            price = int(input("Price: "))
            quality = input("Quality: ")

            item = Saler(title, brand, price, quality)
            catalog.add_item(item)

        elif choice == "3":
            name = input("Which item do you want to buy? ")
            customer.buy(catalog, name)

        elif choice == "4":
            customer.show_cart()

        else:
            print("Invalid option!")


let = start_market()
print(let)
