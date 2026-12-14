# Global variable
x = 10

def display():
    # Local variable
    y = 20

    print("Global variable:", x)
    print("Local variable:", y)

def modify():
    global x
    x = 50
    print("Modified global variable:", x)

display()

modify()

print("Global variable outside function:", x)