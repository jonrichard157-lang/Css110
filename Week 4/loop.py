payment = float(input("what is the payment amount?"))

while payment < 0:
    print("error: payment cannot be negative") 

    payment = float(input("what is the payment amount? "))  

    print(f"the payment amount is ${payment:.2f}")