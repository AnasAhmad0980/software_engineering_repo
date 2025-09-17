count = 0
while count<=5:
    print("Hello "+str(count))
    count = count +1;
print(type(count))
print(count)

n = input("Enter number for which you want table ")
n = int(n)
n1= 1
while n1<=10:
    table = n * n1
    n1 = n1 +1
    if(table == 24):
        break
    if(table == 6):
        continue
    print(table)
name = "Anas Ahmad"
for i in name:
    print(i, end = "")


