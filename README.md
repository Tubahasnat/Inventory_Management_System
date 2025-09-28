## Inventory Management System (Python, OOP)

This project is a simple **Inventory Management System** built in Python using **Object-Oriented Programming (OOP)** concepts.  
It allows you to:

- Add and remove products from an inventory.
- Manage stock levels (update, set, or deduct).
- Create and process customer orders.
- Track total products and unique order IDs.
- Display order details with items, quantities, and total amount.

---

### Project Structure

Inventory_Management_System/
inventory.py # Main program with all classes
README.md # Documentation



---

### Classes & Responsibilities

####  `Product`
- Represents an individual product.
- Tracks `product_id`, `name`, and `price`.
- Maintains a class variable `total_products` to count total products created.

####  `Order`
- Represents a customer order.
- Auto-generates a **unique order ID** using a class variable `order_counter`.
- Stores `customer_name`, ordered `items`, `total_amount`, and `status`.
- Methods:
  - `add_items(product, quantity)`
  - `remove_items(product_id)`
  - `calculate_total()`
  - `display_order()`

####  `Inventory`
- Stores all products and manages stock.
- Methods:
  - `add_products(product, initial_stock)`
  - `remove_items(product_id)`
  - `update_product(product_id, quantity)`
  - `set_stock(product_id, quantity)`
  - `process_order(order)`

---

### Features
- ✅ Add new products with stock.
- ✅ Update stock levels safely.
- ✅ Prevents negative stock.
- ✅ Remove products from inventory.
- ✅ Create customer orders and automatically calculate total amount.
- ✅ Process orders only if stock is available.
- ✅ Track total products and processed orders.


### ConceptS Used

Classes & Objects

Class Variables vs Instance Variables

Encapsulation

Type Checking (isinstance)

Error Handling

List & Dictionary Operations

File Execution (if __name__ == "__main__":)



#### How to Run

* Clone this repository:

git clone https://github.com/your-username/inventory-management-system.git


* Navigate to the project folder:

cd inventory-management-system


* Run the program:

python inventory.py


##### Future Improvements

Add database/file support to save products & orders.

Implement search functionality.

Add user-friendly CLI or GUI.

Support for multiple customers simultaneously.