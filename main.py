import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data.json"

# Load saved data when software starts

products = []
sales = []

try:
    with DATA_FILE.open("r") as file:
        data = json.load(file)

        products = data["products"]
        sales = data["sales"]

except FileNotFoundError:
    print("new software data created ")

def save_data():
    data = {
        "products": products,
        "sales": sales,
    }

    with DATA_FILE.open("w") as file:
        json.dump(data,file,indent=4)


def welcome_message():
    print("=============================")
    print("  inventory & sales management system ")
    print("=============================")

def add_product():
    product_id = input("Enter Product ID: ").strip()

    if product_id =="":
        print("product id cannot be empty !")
        return

    found = False

    for product in products:
        if product["id"] == product_id:
            found = True
            break

    if found == True:
        print("Product ID Already Exists!")

    else:
        product_name = input("Product Name: ").strip()

        if product_name == "":
            print("product name cannot be empty")
            return

        try:
            product_price = float(input("Enter Product Price: "))
            product_quantity = int(input("Product Quantity: "))

        except ValueError:
            print("Please Enter Valid Numbers!")

        else:
            if product_price <= 0 or product_quantity < 0:
                print("Please Enter Positive Values!")

            else:
                product = {
                    "id": product_id,
                    "name": product_name,
                    "price": product_price,
                    "quantity": product_quantity
                }

                products.append(product)
                print("Item Added Successfully!")
                save_data()

def view_product():
     if len(products) == 0:
        print("no product found! ")
     else:
        print("====product list====")
    
        for product in products:
            print("product id:", product["id"])
            print("product name :", product["name"])
            print("product price:", product["price"])
            print("product quantity:", product["quantity"])
            print("===================")        

def update_product():
    search_id = input("enter product id to update")
    found = False
    
    for product in products:
                if product["id"] == search_id:
                    print("product found ")
                    new_name = input("enter new product name :").strip()

                    if new_name == "":
                        print("product name cannot be empty ")
                        return


                    try:
                     new_price = float(input("enter new product price :"))
                     new_quantity = int(input("enter new product quantity :"))
                    except ValueError:
                        print("please enter valid number ")
    
                    else:
                        if new_price <= 0 or new_quantity < 0:
                            print("price must be postive and quantity cannot be negative ")
    
    
                    
                        else:
                           product["name"] = new_name
                           product["price"] = new_price
                           product["quantity"] = new_quantity
    
                           print("product updated sucessfully !")
                           save_data()
    
                    found = True
                    break
    
                if found == False:
                 print("product not found  !")

def delete_product():
    search_id = input("search product id to delete ")
    found = False
    
    for product in products:
        if product["id"] == search_id:
            products.remove(product)
            print("product deleted sucessfully")
            save_data()
            found = True
            break
    
    if found == False:
         print("product not found ")

def manage_sales():
    search_id = input("enter product id to sell :")
    found = False

    for product in products:
        if product["id"] == search_id:
            print("product found !")
            print("product name:", product["name"])
            print("product price :", product["price"])
            print("Available stock :", product["quantity"])

            try:
                sell_quantity = int(input("enter selling quantity "))
            except ValueError:
                print("please enter a valid quantity !")
            else:
                if sell_quantity <= 0:
                    print("please enter a valid quantity !")
                elif sell_quantity > product["quantity"]:
                    print("insufficient stock !")
                else:
                    total_price = product["price"] * sell_quantity
                    product["quantity"] = product["quantity"] - sell_quantity

                    sale = {
                        "id": product["id"],
                        "name": product["name"],
                        "quantity": sell_quantity,
                        "total": total_price
                    }

                    sales.append(sale)

                    print("=====sales bill====")
                    print("product name: ", product["name"])
                    print("product sold:", sell_quantity)
                    print("total amount:", total_price)
                    print("sales completed successfully !")

                    save_data()

            found = True
            break

    if found == False:
        print("product not found")

def view_report():
    total_products = len(products)
    total_stock = 0

    for product in products:
        total_stock += product["quantity"]

    total_sales = len(sales)
    total_revenue = 0

    for sale in sales:
        total_revenue += sale["total"]

    print("=====business report =====")
    print("total products:", total_products)
    print("total available stock:", total_stock)
    print("total sales transaction:", total_sales)
    print("total revenue :", total_revenue)
    print("==========================")

def search_product():
    search_id = input("enter product id to search: ")
    found = False

    for product in products:
        if product["id"] == search_id:
            print("===== PRODUCT DETAILS =====")
            print("product id:", product["id"])
            print("product name:", product["name"])
            print("product price:", product["price"])
            print("product quantity:", product["quantity"])
            print("===========================")

            found = True
            break

    if found == False:
        print("product not found!")

def low_stock_alert():
    found = False

    print("======Low strock product ")

    for product in products:
        if product["quantity"] <=5:
            print("product id:",product["id"])
            print("product name:",product["name"])
            print("available stock:",product["quantity"])
            print("---------------------")
            found = True

    if found == False:
        print("now low sstock product found ")

def sales_history():
    if len(sales) == 0:
        print("no sales history found !")

    else:
        print("=====sales history======")

        for sale in sales:
            print("product id:",sale["id"])
            print("product name:",sale["name"])
            print("quantity sold:",sale["quantity"])
            print("total amount:",sale["total"])
            print("------------------")

    

while True:

    welcome_message()

    print("1. add product")
    print("2. view product")
    print("3. update product")
    print("4. delete product")
    print("5. manage sales")
    print("6. view report")
    print("7. search product")
    print("8. low stock alert ")
    print("9. sales history ")
    print("10. exit ")

    choice = input("enter ur choice ").strip()

    
    if choice == "1":
        add_product()


    elif choice == "2":
        view_product()


    elif choice == "3":
        update_product()
        
    elif choice == "4":
        delete_product()
                 

    elif choice == "5":
        manage_sales()
        

    elif choice == "6":
        view_report()

    elif choice == "7":
        search_product()

    elif choice == "8":
        low_stock_alert()

    elif choice == "9":
        sales_history()

    elif choice == "10":
        print("exiting software...!")
        break

    else:
        print("invalid output")

