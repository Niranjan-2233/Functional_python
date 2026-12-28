'''
# prime numbers
num=11
count=0
for i in range(1,num+1):
    if i%2==0:
        count+=1
if count==2:
    print("Is not prime")
else:
    print("Is prime")



# write your code here
ask=int(input("Enter the number: "))
cube=0
for i in str(ask):
    a=int(i)**len(str(ask))
    cube+=a
if cube==ask:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")

'''




