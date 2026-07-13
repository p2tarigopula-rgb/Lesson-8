a = int(input("Enter your value: "))
b = int(input("Enter your value 2: "))
c = int(input("Enter your value 3: "))

avg = a + b + c /3
print("average =", avg)

if avg > a and avg > b and avg > c:
    print("Average", avg, "Is higher than", a, ",", b, "and", c)

elif avg > a and avg > b:
        print("Average", avg, "Is higher than", a, "and", b,)

elif avg > a and avg > c:
       print("Average", avg, "Is higher than", a, "and", c,)

elif avg > b and avg > c:
       print("Average", avg, "Is higher than", b, "and", c,)

elif avg > a:
        print("Average", avg, "Is just higher than", a)

elif avg > b:
           print("Average", avg, "Is just higher than", b)

elif avg > c:
           print("Average", avg, "Is just higher than", c)
else:
        print("Average is not higher than any of the numbers")