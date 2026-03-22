#define the variables

#the prices
child_meal = float(input("what is the price of a child meal? "))
adult_meal = float(input("what is the price of an adult meal? "))

#amount of peoples

childrens = int(input("how many childrens will take a meal? "))
adults = int(input("how many adults will take a meal? "))

#calculate the total cost

subtotal = (childrens * child_meal) + (adults * adult_meal)
subtotal = round(subtotal, 2)

#display the subtotal

print(f"the subtotal is: ${subtotal}")
#add the tax

sales_tax = float(input("what is the sales tax rate? "))
total_tax = (sales_tax * subtotal) / 100
total_tax = round(total_tax, 2)
print(f"the sales tax rate is: {sales_tax}%")

total = subtotal + total_tax
total = round(total, 2)
print(f"the total is: ${total}")

#payment amount

payment = float(input("what is the payment amount?"))
change = payment - total 
change = round(change, 2)
print(f"the change is: ${change}")


                         