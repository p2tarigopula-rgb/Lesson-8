math = int(input("enter your marks for math: "))
english = int(input("enter your marks for english: "))
history = int(input("enter your marks for history: "))
science = int(input("enter your marks for science: "))
Gym = int(input("enter your marks for Gym: "))

perc = (math+english+history+science+Gym / 500)*100
print(perc)

if perc > 90 and perc <= 100:
    print("your grade is A1")

elif perc > 80 and perc <= 90:
    print("your grade is A2")

elif perc > 70 and perc <= 80:
    print("your grade is B1")

elif perc > 60 and perc <= 70:
    print("your grade is B2")

elif perc > 50 and perc <=60:
    print("your grade is C1")

elif perc > 40 and perc <= 50:
    print("your grade is C2")

elif perc > 30 and perc <= 40:
    print("your grade is D1")

else:
    print("You are below 30")