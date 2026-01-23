#Variable - It shouldn't start with number, and should not contain hyphen(-) in it

count=5                     #int datatype variable
price=99.99                 #float datatype variable
name="Sabari Krishnan B"    #string datatype variable
is_active=True              #boolean datatype variable

#Falsy values - [], 0, False, None,""

# Even or odd
value=90

if value%2==0:
    print("Even")
else:
    print("Odd")

#Login check

password="Sabari@12324"

if password=="Sabari@1234":
    print("Login Success!")
else:
    print("Login failed!")

#Biggest of 2 numbers

num1=90
num2=891

if num1>num2:
    print(num1,"is bigger")
else:
    print(num2,"is bigger")

#Discount based on amount

amount=230

if amount>2000:
    print("Eligible for discount!")
else:
    print("Not eligible for discount!")

#Check number is +ve or -ve or zero

number=-90

if number>0:
    print(number,"is positive")
elif number<0:
    print(number,"is negative")
else:
    print(number,"is Zero")

#Fruit available or not

fruits=['mango','apple','cherry']

if "banana" in fruits:
    print("Banana is available")
else:
    print("Banana is not available")