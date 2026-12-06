
import json
import getpass
import sys
from pathlib import Path


class Inventory:

    database = "db.json"

    def __init__(self):
        self.data = {}

    # ==================================================
    #                  PIN VERIFICATION
    # ==================================================

    def Verification(self):

        try:
            if not Path(self.database).exists():
                print("\nDatabase file not found!")
                sys.exit()

            with open(self.database, "r") as fs:
                self.data = json.load(fs)

            if not isinstance(self.data, dict):
                print("Invalid database structure!")
                sys.exit()

            if "PIN" not in self.data or "products" not in self.data:
                print("Invalid database configuration!")
                sys.exit()

            entered_pin = getpass.getpass(
                "\nEnter Application PIN: "
            )

            if entered_pin == self.data["PIN"]:
                print("\nAccess Granted!")
                return True

            else:
                print("\nIncorrect PIN! Access Denied.")
                sys.exit()

        except (json.JSONDecodeError, OSError) as err:
            print(f"\nDatabase Error: {err}")
            sys.exit()

    # ==================================================
    #                   UPDATE DATABASE
    # ==================================================

    def update(self):

        with open(self.database, "w") as fs:
            json.dump(self.data, fs, indent=4)

    # ==================================================
    #                 GENERATE PRODUCT ID
    # ==================================================

    def generateProductID(self):

        products = self.data.get("products", [])

        if not products:
            return "P001"

        ids = [
            int(product["product_id"][1:])
            for product in products
        ]

        next_id = max(ids) + 1

        return f"P{next_id:03d}"

    # ==================================================
    #                    ADD PRODUCT
    # ==================================================

    def addProduct(self):

        try:
            product_id = self.generateProductID()

            print("\n" + "=" * 50)
            print("                 ADD PRODUCT")
            print("=" * 50)

            name = input("Enter Product Name: ").strip()
            category = input("Enter Category: ").strip()

            if not name or not category:
                print("\nName and category cannot be empty!")
                return

            purchase_price = float(
                input("Enter Purchase Price: ")
            )

            selling_price = float(
                input("Enter Selling Price: ")
            )

            quantity = int(
                input("Enter Quantity: ")
            )

            if purchase_price < 0 or selling_price < 0:
                print("\nPrice cannot be negative!")
                return

            if quantity < 0:
                print("\nQuantity cannot be negative!")
                return

            product = {
                "product_id": product_id,
                "name": name,
                "category": category,
                "purchase_price": purchase_price,
                "selling_price": selling_price,
                "quantity": quantity
            }

            self.data["products"].append(product)

            self.update()

            print("\nProduct Added Successfully!")
            print(f"Generated Product ID: {product_id}")

        except ValueError:
            print("\nInvalid input! Enter valid numeric values.")

    # ==================================================
    #                   DISPLAY PRODUCT
    # ==================================================

    def displayProduct(self, product):

        print("\n" + "=" * 50)
        print("                PRODUCT DETAILS")
        print("=" * 50)

        print(f"Product ID     : {product['product_id']}")
        print(f"Product Name   : {product['name']}")
        print(f"Category       : {product['category']}")
        print(f"Purchase Price : Rs. {product['purchase_price']}")
        print(f"Selling Price  : Rs. {product['selling_price']}")
        print(f"Quantity       : {product['quantity']}")

        print("=" * 50)

    # ==================================================
    #                    VIEW PRODUCTS
    # ==================================================

    def viewProduct(self):

        products = self.data.get("products", [])

        print("\n" + "=" * 75)
        print("                         ALL PRODUCTS")
        print("=" * 75)

        if not products:
            print("\nNo Products Available!")
            return

        print(
            f"{'ID':<10}"
            f"{'NAME':<20}"
            f"{'CATEGORY':<18}"
            f"{'PRICE':<12}"
            f"{'QUANTITY':<10}"
        )

        print("-" * 75)

        for product in products:

            print(
                f"{product['product_id']:<10}"
                f"{product['name']:<20}"
                f"{product['category']:<18}"
                f"{product['selling_price']:<12}"
                f"{product['quantity']:<10}"
            )

        print("-" * 75)
        print(f"Total Products: {len(products)}")
        print("=" * 75)

    # ==================================================
    #                   SEARCH PRODUCT
    # ==================================================

    def searchProduct(self):

        products = self.data.get("products", [])

        print("\n" + "=" * 50)
        print("                 SEARCH PRODUCT")
        print("=" * 50)

        print("1. Search by Product ID")
        print("2. Search by Product Name")
        print("3. Back to Main Menu")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":

            search_id = input(
                "\nEnter Product ID: "
            ).strip().upper()

            for product in products:

                if product["product_id"].upper() == search_id:

                    self.displayProduct(product)
                    return

            print("\nProduct Not Found!")

        elif choice == "2":

            search_name = input(
                "\nEnter Product Name: "
            ).strip().lower()

            if not search_name:
                print("\nProduct name cannot be empty!")
                return

            found = False

            for product in products:

                if search_name in product["name"].lower():

                    self.displayProduct(product)
                    found = True

            if not found:
                print("\nProduct Not Found!")

        elif choice == "3":
            return

        else:
            print("\nInvalid Choice!")

    # ==================================================
    #                   UPDATE PRODUCT
    # ==================================================

    def updateProduct(self):

        products = self.data.get("products", [])

        print("\n" + "=" * 50)
        print("                 UPDATE PRODUCT")
        print("=" * 50)

        product_id = input(
            "Enter Product ID: "
        ).strip().upper()

        for product in products:

            if product["product_id"].upper() == product_id:

                print("\nProduct Found!")

                self.displayProduct(product)

                print("\nSelect Details to Update:")
                print("1. Product Name")
                print("2. Category")
                print("3. Purchase Price")
                print("4. Selling Price")
                print("5. Quantity")
                print("6. Update All Details")
                print("7. Cancel")

                choice = input("\nEnter Your Choice: ")

                try:

                    if choice == "1":

                        name = input("Enter New Name: ").strip()

                        if not name:
                            print("Name cannot be empty!")
                            return

                        product["name"] = name

                    elif choice == "2":

                        category = input("Enter New Category: ").strip()

                        if not category:
                            print("Category cannot be empty!")
                            return

                        product["category"] = category

                    elif choice == "3":

                        price = float(input("Enter New Purchase Price: "))

                        if price < 0:
                            print("Price cannot be negative!")
                            return

                        product["purchase_price"] = price

                    elif choice == "4":

                        price = float(input("Enter New Selling Price: "))

                        if price < 0:
                            print("Price cannot be negative!")
                            return

                        product["selling_price"] = price

                    elif choice == "5":

                        quantity = int(input("Enter New Quantity: "))

                        if quantity < 0:
                            print("Quantity cannot be negative!")
                            return

                        product["quantity"] = quantity

                    elif choice == "6":

                        name = input("Enter New Name: ").strip()
                        category = input("Enter New Category: ").strip()
                        purchase = float(input("Enter New Purchase Price: "))
                        selling = float(input("Enter New Selling Price: "))
                        quantity = int(input("Enter New Quantity: "))

                        if not name or not category:
                            print("Name and category cannot be empty!")
                            return

                        if purchase < 0 or selling < 0 or quantity < 0:
                            print("Values cannot be negative!")
                            return

                        product["name"] = name
                        product["category"] = category
                        product["purchase_price"] = purchase
                        product["selling_price"] = selling
                        product["quantity"] = quantity

                    elif choice == "7":

                        print("\nUpdate Cancelled!")
                        return

                    else:

                        print("\nInvalid Choice!")
                        return

                    self.update()

                    print("\nProduct Updated Successfully!")

                    self.displayProduct(product)

                except ValueError:
                    print("\nInvalid input! Please enter valid values.")

                return

        print("\nProduct Not Found!")


# ==================================================
#              MAIN INVENTORY MENU
# ==================================================

obj = Inventory()

print("\n" + "=" * 50)
print("          INVENTORY MANAGEMENT SYSTEM")
print("=" * 50)

if obj.Verification():

    print("\nPRODUCT MANAGEMENT")
    print("-" * 50)

    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")

    print("\nSTOCK MANAGEMENT")
    print("-" * 50)

    print("6. Stock In")
    print("7. Stock Out")
    print("8. Low Stock Report")
    print("9. Inventory Value")

    print("\nSYSTEM")
    print("-" * 50)

    print("10. Exit")

    print("\n" + "=" * 50)

    try:

        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            obj.addProduct()

        elif choice == 2:
            obj.viewProduct()

        elif choice == 3:
            obj.searchProduct()

        elif choice == 4:
            obj.updateProduct()

        elif choice == 5:
            print("Delete Product - Coming Soon")

        elif choice == 6:
            print("Stock In - Coming Soon")

        elif choice == 7:
            print("Stock Out - Coming Soon")

        elif choice == 8:
            print("Low Stock Report - Coming Soon")

        elif choice == 9:
            print("Inventory Value - Coming Soon")

        elif choice == 10:
            print("\nThank you for using Inventory Management System!")

        else:
            print("\nInvalid Choice!")

    except ValueError:
        print("\nPlease enter a valid menu number!")
