num= int(input("Enter a Number:"))
count= 0
if num >= 1:
    for i in range( 1,num+1):
        if num % i ==0:
            count = count +1 
            break 
else:
    print("-1 not considered as prime number ")

if count ==2 :
    print(num,"prime number")
else:
    print("Not a prime number")