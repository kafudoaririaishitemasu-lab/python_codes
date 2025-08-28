numb = int(input ("Enter a number for check its prime or not\n"))
i = 2
count = 0
while(i <= numb/2):
    if(numb % i == 0):
        count = count + 1
    i = i + 1    
if(count == 0):
    print(numb,"is prime number\n")
else:
    print(numb,"is not priime number\n")