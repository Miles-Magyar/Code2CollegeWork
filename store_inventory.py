import random
import json
class Product:
    def __init__(self, name, price, quantity):
      self.prodID = random.randint(1000, 5000)
      self.name = name.lower()
      self.price=price
      self.quantity=quantity 
    def features(self):
      return {"id": self.prodID, "name": self.name, "price": self.price, "quantity": self.quantity}
    def display_inventory(self):
      for attribute, value in self.features().values():
        print(f"{attribute}: {value}")
      print("-----")
def display_menu(initial_products):
  in_loop = True
  product_list = initial_products
  while(in_loop):
    user_input = input("1. View Inventory\n2. Add Product\n3. Remove Product\n4. Exit")
    if(user_input == "1"):
      for products in product_list:
        products.display_inventory()
    elif(user_input == "2"):
      try:
        product_list.append(Product(input("What is the product name?"), float(input("What is the product price?")), float(input("What is the product quantity?"))))
      except ValueError:
        print("Could not parse numerical price or quantity values.")
    elif(user_input == "3"):
      product_list = [products for products in product_list if item.prodID != input("What product ID to remove?").lower()]
    elif(user_input == "4"):
      print("Exiting...")
      in_loop = False
    else:
      print("Invalid input, please try again.")
    with open("store.json", "w") as f:
      json.dump([products.features() for products in product_list], f, indent=2)
loaded_products = []
try:
    with open("store.json", "r") as f:
        loaded_data = json.load(f)
        if isinstance(loaded_data, list):
            for item in loaded_data:
                loaded_products.append(Product(item["name"], item["price"], item["quantity"], item["id"]))
except (FileNotFoundError, json.JSONDecodeError):
    with open("store.json", "w") as f:
        json.dump([], f, indent=2)
display_menu(loaded_products)
