a = int(input("enter first number:"))
opp = input("enter opp:")
b = int(input("enter second number:"))

ans1 = a + b
ans2 = a - b
ans3 = a * b
ans4 = a / b
ans5 = a % b

if opp == "+":
    print(ans1)
elif opp == "-":
    print(ans2)
elif opp == "*":
    print(ans3)
elif opp == "/":
    if b != 0:
        print(ans4)
    else:
        print("not divided")  
elif opp == "%":
    print(ans5)
else:
    print("sorry")  
