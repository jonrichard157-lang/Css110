clients = []

clients.append("jonas")
clients.append("maria")

new_client = ""

while new_client != "exit":

    new_client = input("Enter a new client name: ")

clients.append(new_client)

print("the clients are:")
for client in clients:
    print(f"{client}")

x = 5
x += 1
print (x)