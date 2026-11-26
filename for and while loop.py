'''wap to print the no.s from 1 to 10 using for loop
for i in range(1,11):
    print(i)

# Using while looop
x=1
while x<11:
    print(x)
    x+=1

# wap to print the no.s in reverse ordre using for loop
for i in range(10,0,-1):
    print(i)

# using while loop
x=10
while x>0:
    print(x)
    x-=1

# wap to find sum and avg of first n natural no.
n=int(input("Enter a no."))
s=0
for i in range(1,n+1):
    s=s+i
print("Sum: ",s)
print("avg: ",s/n)

# wap to find rhe factorial of any no. using for loop
n=int(input("Enter a no."))
fac=1
for i in range(1,n+1):
    fac=fac*i
print("factorial: ",fac)

# using while loop
n=int(input("Enter a no."))
fac=1
while n>0:
    fac=fac*n
    n-=1
print(fac)

# wap to print the fibonacci series
n=int(input("Enter a no."))
a=0
b=1
for i in range(n):
    print(a,end="")
    temp=a
    a=b
    b=temp+b
# wap to find sum of digits of a no.
n=int(input("Enter a no."))
s=0
while n>0:
    dgt=n%10
    s=s+dgt
    n=n//10
print(s)

# wap to count the digits of a no.
n=int(input("Enter a no."))

s=0
while n>0:
    s=s+1
    n=n//10
print(s)

# wap to check whether a no. is perfect no. or not
n=int(input("Enter a no."))
s=0
for i in range(1,n):
    if n%i==0:
        s=s+i
if s==n:
    print("Perfect no.")
else:
    print("Not a perfectt no.")

# wap to check whetheer a given no. is prime or composite
n=int(input("Enter a no."))
c=0
for i in range(1,n+1):
    if n%i==0:
        c=c+1
if c==2:
    print("its a prime no.")
else:
    print("its a composite no.")

# wap to check whether the entered no. is armstrong or not
n=int(input("Enter a no."))
s=0
a=n
while n>0:
    dgt=n%10
    s=s+dgt**3
    n=n//10
if a==s:
    print("armstrong no.")
else:
    print("not an armstrong no.")

# wap to print table of n
n=int(input("Enter a no."))
y=1
while y<11:
    print(n,"*",y,"=",n*y)
    y+=1

#using for loop
n=int(input("Enter a no."))
for i in range(1,11):
    print(n,"*",i,"=",n*i)

# for all kinds of armstrong no.
n=int(input("Enter a no."))
t=str(n)
s=0
a=n
while n>0:
    dgt=n%10
    s=s+dgt**(len(t))
    n=n//10
if a==s:
    print("armstrong no.")
else:
    print("not an armstrong no.")

# palindrome
x=int(input("enter"))
y=str(x)
a=y[::-1]
s=int(a)
if s==x: 
    print("palindrome")
else:
    print("not palindrome")'''

# Matchcase
a=int(input("Enter 1st no."))
b=int(input("Enter 2nd no."))
print("enter 1:add enter 2:sub enter 3:mul enter 4:div")
choice=int(input("enter your choice"))
match choice:
           case 1:print(a+b)
           case 2:print(a-b)
           case 3:print(a*b)
           case 4:print(a/b)
           case _:print("wrong choice")


    

    
        
    
    
    
    
    

