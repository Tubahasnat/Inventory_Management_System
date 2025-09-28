class Product:

  total_products = 0 # class variable

  def __init__(self , product_id : int , name : str , price : float):
    self.product_id = product_id
    self.name  = name
    self.price = price
    Product.total_products += 1

  def display_info(self):
    print(f"Product_id : {self.product_id}")
    print(f"Name : {self.name}")
    print(f"Price : {self.price:.2f}")

  @classmethod
  def get_total_products(cls):
    return cls.total_products


class Order:
  """Order class to manage customer order.Use class variable to generate unique id"""
  order_counter = 100

  def __init__(self , customer_name):
    Order.order_counter += 1
    self.order_id = Order.order_counter
    self.customer_name = customer_name
    self.items = [] # list of tuples(product , quantity)
    self.total_amount = 0.0
    self.status = "Pending"


  def add_items(self , product : Product , quantity : int):
      """Add item to the order"""
      if not isinstance(product , Product):
        raise ValueError("Invalid product object")
      if quantity <= 0:
        raise ValueError("Product quantity must be positive")

      # check if product already exits in order > update quantity
      for i , (existing_product , existing_qty) in enumerate(self.items):
          if existing_product.product_id == product.product_id:
            self.items[i] = (existing_product , existing_qty + quantity)
            self.calculate_total()
            return
      # add new items to the order
      self.items.append((product , quantity))
      self.calculate_total()



  def remove_items(self , product_id : str):
    """Remove item from order by product_id"""
    for i , (product , quantity) in enumerate(self.items):
      if product.product_id == product_id:
        del self.items[i]
        self.calculate_total()
        return True
    return False


  def calculate_total(self):
    """Calculate total amount for the order"""
    self.total_amount = sum(product.price * quantity for product , quantity in self.items)
    return self.total_amount


  def display_order(self):
    """Calculate total amount for the product"""
    print(f"Order ID : {self.order_id}")
    print(f"Customer_name : {self.customer_name}")
    print(f"Order status : {self.status}")
    print("Items")
    if not self.items:
      print("No items in order")
    else:
      for product , quantity in self.items:
        item_total = product.price * quantity
        print(f" {product.name} (ID : {product.product_id}) * {quantity} @ ${product.price:.2f} = ${item_total:.2f}")
    print(f"Total amount : {self.total_amount:.2f}")
    print("=" * 40)



class Inventory:
  """Inventory management"""
  def __init__(self):
    self.products = {}  # product_id -> Product
    self.stock = {}     # product_id -> quantity

  def add_products(self , product ,initial_stock  = 0):
    if product.product_id in self.products:
      print(f"Warning : Product {product.product_id} already exists.Updating stocks instead")
      self.update_product(product.product_id, initial_stock)
      return


    self.products[product.product_id] = product
    self.stock[product.product_id] = initial_stock
    print(f"Product '{product.name}' (ID : {product.product_id}) added to inventory with {initial_stock} units ")

  def remove_products(self , product_id : str):
    """Remove products from inventory"""
    if product_id not in self.products:
      print(f"Error : Product {product_id} not found in inventory")
      return False


    product_name = self.products[product_id].name
    del self.products[product_id]
    del self.stock[product_id]
    print(f"Product {product_name} removed from inventory")
    return True

  def update_product(self , product_id:str , quantity : int):
    """Update stock level for the product """
    if product_id not in self.products:
      print(f"Error : Product {product_id} not in inventory")
      return False

    if quantity < 0 and abs(quantity) > self.stock[product_id]:
      print(f"Cannot reduce stock by {abs(quantity)} , Current stock : {self.stock[product_id]}")
      return False


    self.stock[product_id] += quantity
    product_name = self.products[product_id].name
    print(f"Stock updated for '{product_name}'. New stock: {self.stock[product_id]}")
    return True

  def set_products(self , product_id : str , quantity : int):
    """Set exact stock level for the products"""
    if product_id not in self.products:
      print(f"Error : Product {product_id} not available in inventory")
      return False

    if quantity < 0:
      print("Stock level cannot be negative")
      return False

    self.stock[product_id] = quantity
    product_name = self.products[product_id].name
    print(f"Stock for '{product_name}' set to {quantity }units")
    return True


  def process_order(self , order : Order):
    """Process the order if all items available.Deduct stock and update order status"""
    # First check if all the items available
    for product , quantity in order.items:
      if product.product_id not in self.products:
        print(f"Product {product.product_id} not found in inventory")
        return False

      available = self.stock.get(product.product_id)
      if available < quantity:
        print(f"Insufficient stock for '{product.name}' . Required : {quantity} Available : {available}")
        return False

        #if all items available process the order
    for product , quantity in order.items:
      self.stock[product.product_id] -= quantity

    order.status = "Processed"
    order.calculate_total()
    print(f"Order {order.order_id} processed successfully.Total : ${order.total_amount:.2f}")
    return True

# Example usage and testing
def main():
  print(".......................Inventory Management System..................................")

  inventory = Inventory()
  print("")
  #create product with signature
  laptop = Product("P001" , "Gaming laptop" , 1299.99)
  mouse = Product("P002" , "Wireless mouse" , 27.99)
  keyboard = Product("P003" , "Mechanical keyboard" , 89.99)
  headphones = Product("P004" , "Noise cancelling headphones" , 199.99)

  print("Adding products to the inventory")


  inventory.add_products(laptop ,  50)
  inventory.add_products(mouse ,  15)
  inventory.add_products(keyboard ,  40)
  inventory.add_products(headphones ,  35)
  print("=" * 40)

  print("Creating and processing order")
  print("")
  #create first order
  order1 = Order("John Doe")
  order1.add_items(laptop , 2)
  order1.add_items(mouse , 7)
  order1.add_items(headphones , 5)
  order1.display_order()


  print("Processing 1st order")
  inventory.process_order(order1)
  print("=" * 40)


  #create second order
  order2 = Order("Alice")
  order2.add_items(laptop , 1)
  order2.add_items(mouse , 2)
  order2.add_items(keyboard , 5)
  order2.display_order()


  print("Processing 2st order")
  inventory.process_order(order2)
  print("=" * 40)

  print("Final Stock Level")
  for pid , product in inventory.products.items():
    print(f" {pid} : {product.name} -> {inventory.stock.get(pid ,0)} units")

if __name__ == "__main__":
   main()