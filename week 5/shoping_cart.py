#Welcome to the shopping cart program!

print("Welcome to the shopping cart program!")

#fix variables

cart_names = []
cart_prices = []
choice = ""

#loop for menu

while choice != "5":

    #show the menu
    choice = input("chose the menu: \n1. Add item \n2. View cart \n3. Remove item \n4. compute total \n5. Exit\n")

#ADD THE ITEM TO THE CART

    if choice == "1":
        item = input("Please enter the name of the item you want to add to your cart: ")
        price = float(input(f"Please enter the price of the {item}: "))
        cart_names.append(item)
        cart_prices.append(price)
        print(f"{item} has been added to your cart at a price of ${price:.2f}.")  

        #VIEW THE CART
    
    elif choice == "2":
        print("Your cart contains the following items:")
        if len(cart_names) == 0:
            print("Your cart is empty.")
        for cart in range(len(cart_names)):
            print(f"{cart + 1}. {cart_names[cart]} - ${cart_prices[cart]:.2f}")

            #REMOVE AN ITEM

    elif choice == "3":
        item_to_remove = int(input("Please enter the number of the item you want to remove from your cart: "))
        if 1 <= item_to_remove <= len(cart_names):
            removed_item = cart_names.pop(item_to_remove - 1)
            removed_price = cart_prices.pop(item_to_remove - 1)
            print(f"{removed_item} has been removed from your cart.")

            #ELSE FOR INVALID ITEM NUMBER

        else:
            print("Invalid item number. Please try again.") 
        
        #COMPUTE THE TOTAL PRICE OF THE ITEMS IN THE CART
             
    elif choice == "4":
        total = sum(cart_prices)
        print(f"The total price of the items in your cart is: ${total:.2f}")

        #EXIT THE PROGRAM

    elif choice == "5": 
        print("Thank you for using the shopping cart program!")
        break
    
    else:
        print("Invalid choice. Please try again.")


    
    

