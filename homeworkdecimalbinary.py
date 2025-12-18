decimal = float(input("Enter a decimal number: "))
binary = ""

while decimal > 0:
    binary = str(decimal % 2) + binary
    decimal //= 2

print(f"The binary code for {decimal} is {binary}" or 0)