class Menu_item:
    def __init__(self , name , price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name} - {self.price} EGP'
    
# ========================================================== 

class Menu:
    def __init__(self):
        self.items = []

    def add_item(self , item):
        if item in self.items:
            print(f' item {item} is already exist')
        else:
            self.items.append(item)
    
    def show_menu(self):
        print("---------- MENU ------------")
        if len(self.items)==0:
            print('Menu is Empty')
        else:
            for i , item in enumerate(self.items , start= 1):
                print(f'{i} . {item}')
           

    # ===========================================================
class Order:
    def __init__(self):
        self.items = []
    
    def add_item(self , item):
        self.items.append(item)

    def get_total(self):
        return sum( item.price for item in self.items )
    
    def show_order(self):
        print("\n Your Order: ")

        for item in self.items:
            print(f'- {item.name } ({item.price}EGP)')
        print(f' Total: {self.get_total()} EGP')

    # ===========================================================

class Restaurant:
    def __init__(self , name):
        self.name = name
        self.menu = Menu()
        self.orders = []

    def take_order(self):
        order = Order()
        self.menu.show_menu()

        while True:
            choice = input("Enter item number (or 'done' to finish) : ")
            if choice.lower()=='done':
                break
            
            try:
                index = int(choice) -1
                if 0 <= index < len(self.menu.items):
                    order.add_item(self.menu.items[index])
                else:
                    print('Invalic Choice')
            except ValueError:
                print('Please enter a valid number ')

        self.orders.append(order)
        order.show_order()

    # ============================================================

def main():
    restaurant = Restaurant("AboAli Dinner")
    
    restaurant.menu.add_item(Menu_item("Pizza          ", 80))
    restaurant.menu.add_item(Menu_item("Burger         ", 60))
    restaurant.menu.add_item(Menu_item("Pasta          ", 70))
    restaurant.menu.add_item(Menu_item("Pepsi          ", 20))
    restaurant.menu.add_item(Menu_item("V Cola         ", 20))
    restaurant.menu.add_item(Menu_item("Fried Checken  ", 120))
    restaurant.menu.add_item(Menu_item("Margerita      ", 180))
    restaurant.menu.add_item(Menu_item("Fish sengary   ", 130))
    restaurant.menu.add_item(Menu_item("7up            ", 20))
    restaurant.menu.add_item(Menu_item("Frize          ", 55))

    restaurant.take_order()


if __name__ == "__main__":
    main()

# ===============================================================