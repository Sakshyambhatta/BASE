a = int(input())
if(a <0):
    print("invalid")

elif(a>=85 and a<=100):
    print("A")

elif(a>=70 and a<=84):
    print("B")

elif(a>=50 and a<=69):
    print("C")

elif(a>=0 and a<=49):
    print("F")

else:
    print("invalid")