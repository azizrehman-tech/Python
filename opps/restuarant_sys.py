class MenuItem:
    def __init__(self,name,price,category,is_vegetarian):
        self.name = name
        self.price = price
        self.category = category
        self.is_vegetarian = is_vegetarian
    
    def display_info(self):
        veg_status = "Vegetarian" if self.is_vegetarian else "Non-Vegetarian"
        return f"Item: {self.name}, Price: ${self.price:.2f}, Category: {self.category}, Type: {veg_status}"
    
    def apply_discount(self,discount_percentage):
        discount_amount = self.price * (discount_percentage / 100)
        self.price -= discount_amount
        return self.price
    def __str__(self):
        return self.display_info()
    
    def __repr__(self):
        status="Vegetarian" if self.is_vegetarian else "Non-Vegetarian"
        return f"MenuItem(name={self.name}, price={self.price}, category={self.category}, Status={self.status})"
        
    def __it__(self,other):
        return self.price < other.price
    def __eq__(self,other):
        return self.category==other.category
    
class Order:
    def __init__(self,order_number,customer_name,status="pending"):
        self.order_number=order_number
        self.customer_name=customer_name
        self.status=status
        self.items=[]
        
    def add_menu(menu_item,quantity):
        self.items.append((menu_item,quantity))
    
    def remove_by_name(self,menu_item_name):
        for item in self.items:
            if item[0].name==menu_item_name:
                self.items.remove(item)
                return item[0]
        return "Item not found"
    
    def update_quantity(self,name,qty):
        for item in self.items:
            if item.name.lower()==name.lower():
                item.quantity=qty
                print(f"Updated quantity of '{name}' to {qty}")
        print(f"Item '{name}' not found.")
        
    
    
    
                
                
            
        
        

menu=MenuItem("Pasta",12.99,"Main Course",True)
print(menu)
menu.apply_discount(10)
print(menu)
menu1=MenuItem("Chicken Curry",15.99,"Main Course",False)
m1=menu==menu1
print("Are both items in the same category?",m1)
m2=menu.price<menu1.price
print("Is the first item cheaper than the second?",m2)
print(menu.display_info())
    
        
    
        