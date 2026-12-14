a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

##########################################################################

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth
perimeter = 2 * (length + breadth)

print("Area:", area)
print("Perimeter:", perimeter)

#########################################################
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print("Total bill:", total)


#######################################################################

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

fruit = input("Enter fruit name: ")

if fruit in fruits:
    print("Fruit is available")
else:
    print("Fruit is not available")



###############################################################################3

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

################################################################################