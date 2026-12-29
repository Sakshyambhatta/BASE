a =int(input())

b =int(input())

c =int(input())

if(a<=0 or b<=0 or c<=0 or a+b<=c or a+c<=b or b+c<=a):
    print("not a triangle")
    
elif(b==c and c==a and b==a):
    print("equilateral")

elif(b==c and b!=a or b==a and b!=c or a==c and c!=b ):
    print("isosceles")


elif(a!=b and b!=c and c!=a):
    print("scalene")

