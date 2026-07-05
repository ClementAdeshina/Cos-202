import os

def clear_screen():
    os.system("cls" if os.name=="nt" else "clear")

def show_menu():
    print("MATHEMATICAL CALCULATOR - MC")
    print("+ - * / \\ % ^ C OFF")

def calculate(a,op,b):
    if op=="+": return a+b
    elif op=="-": return a-b
    elif op=="*": return a*b
    elif op=="/": return "Error: Division by Zero!" if b==0 else a/b
    elif op in ("\\","//"): return "Error: Division by Zero!" if b==0 else a//b
    elif op=="%": return "Error: Division by Zero!" if b==0 else a%b
    elif op in ("^","**"): return a**b
    return "Invalid Operator"

while True:
    show_menu()
    op=input("Operator: ").strip()
    if op.upper()=="OFF": break
    if op.upper()=="C":
        clear_screen(); continue
    try:
        x=float(input("First: ")); y=float(input("Second: "))
    except:
        print("Invalid input"); continue
    print(calculate(x,op,y))
