print("Ciao! Come ti chiami?")
nome = input("Nome: ")
print(f"Piacere, {nome}!")

eta = int(input("Quanti anni hai? "))
if eta >= 18:
    print("Sei maggiorenne!")
else:
    print(f"Tra {18 - eta} anni sarai maggiorenne")

for i in range(3):
    print(f"Conto: {i + 1}")
