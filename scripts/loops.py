#for loop   - used when know how many times to repeat
#           - can loop over collection(list, string, range)
#           - Can loop with range, range(sta,sto), range(sta,sto,ste), over string, over list
#           - over dictionary

#For loop - Sum of first N numbers

n=10
total=0
for i in range(1,n+1):
    total=total+i
print(total)

#For loop - Sum of first N numbers (Only even)

n=10
total=0
for i in range(1,n+1):
    if i%2==0:
        total=total+i
print(total)

#For loop - Print 0 to 10 numbers on one line

for i in range(11):
    print(i,end=" ")
print("\n")


#For loop - Count vowels in a string
input="Sabari is learning python"

vowels="aeiou"
vowelsCount=0

for ch in input.lower():
    if ch in vowels:
        vowelsCount+=1
print("Vowels count:",vowelsCount)

#For loop - Reverse a string in manual

inputString="Sabari"
output=""

for ch in inputString:
    print(ch)
    output=ch+output

    if(ch=="r"):
        break
print(output)

#For loop - range, step

for i in range(0,10,2): #(Start, stop, step)
    print(i)