age = int(input())
n = input() #day of the week

if( age<= 0):
    print("invalid")

elif(age < 13 and n!= ("wednesday") ):
    print("150")

elif(age < 13 and n== ("wednesday") ):
    print(150-(20/100)*150)

elif(age < 60 and age >= 13 and  n==("wednesday")):
        print(300-(20/100)*300)

elif(age < 60 and age >= 13 and  n!=("wednesday")):
        print(300)

elif(age >= 60 and   n==("wednesday")):
        print(200-(20/100)*200)

elif(age >= 60 and   n!=("wednesday")):
        print(200)

else:
       print("invalid")
    
