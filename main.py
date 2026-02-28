zanumber=int(input("Enter za number"))
count=1
for i in range(len(str(zanumber))):
    digit=zanumber%10
    zanumber=zanumber//10
    count=count*digit
print(count)
