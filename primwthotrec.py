n=int(input("Enter the number: "))
if n<=1:
    print("the number is  not a prime",n)
else:
    for i in range(2,n):
        if n%2 == 0:
           print("The number is  not prime",n)
           break
    else:
        print("the number is prime:",n)
