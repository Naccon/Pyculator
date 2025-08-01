from art import logo
print(logo)
def add(n1, n2):
    return n1 + n2

def subtract(n1,n2):
    return n1 - n2

def multiply(n1,n2):
    return n1 * n2

def divide(n1,n2):
    return n1 / n2
dictionary={
    '+' : add,
    '-' : subtract,
    '*' : multiply,
    '/' : divide
}
def calculator():
    num1=float(input("What's the first number?: "))
    loop=True
    while loop:
        for symbol in dictionary:
            # print(num1)
            print(symbol)
        sign=input("Pick an operation: ")
        if sign not in dictionary:
            print("Invalid operation! Try again.")
            continue
        num2=float(input("What's the next number?: "))
        if sign=="/" and num2==0:
            print(f"{num1} Cannot divide by zero. Try again")
            continue
        result=dictionary[sign](num1,num2)
        print(f"{num1}{sign}{num2}={result}")
        choice = str(input("Type 'y' to continue calculating with 1.0, or type 'n' to start a new calculation: "))
        if choice == "y":
            num1 = result
        else:
            loop=False
            print("\n"*50)
            calculator()#loop under loop

calculator()