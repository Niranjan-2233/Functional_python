# # def calcualte(price=2,quantity):
# #     # SyntaxError: parameter without a default follows parameter with a default
# #     amount=price*quantity
# #     price(amount)
# # calcualte(23,2)


# # def calcualte(price,quantity):
# #     amount=price*quantity
# #     print(amount)
# # calcualte(price=23,2) #positional argument follows keyword argument

# # Positional arbitrary argument
# def avg(*num):
#     total=0
#     count=0
#     for i in num:
#         total+=i
#         count+=1
#     average=total/count
#     print(average)
# avg(1,2,3,4,5,6)

# # keyword arbirary ragument
# def revenue(**month):
#     total=0
#     for rev in month.values():
#         total+=rev
#     print(total)
# revenue(jan=23000,feb=56787,march=87654,apr=76544)

# y=200
# x=300

# def cal():
#     a=20
#     b=30
#     y=y+10
#     print(y) #cannot access local variable 'y' where it is not associated with a value
# cal()

# y=300
# def cal():
#     a=20
#     b=30
#     global y #using a global keyword we can access a variable from 
#     y=y+10
#     print(y)
# cal()


# total_seats=5
# price=250

# def booking(name,quantity):
#     global total_seats
#     if quantity<=total_seats:
#         amount=price*quantity
#         print(f'''
# name: {name}
# Number of seats: {quantity}
# Price per-seat : {price}
# Total amount : {amount}
# ''')
        
#         total_seats=total_seats-quantity
#     else:
#         print("Seats are not avalible")
# booking('niranjan',2)


# def fun(n1,n2):
#     result=n1+n2
#     return result

# print(fun(10,30))
# result= fun(10,30)
# print(result)

# def n():
#     a=10
#     b=20
#     c=40
#     return a,b,c
# print(n())
# t=n()

# n1,n2,n3=t
# print(n1)

# def selling(mrp,dic):
#     dp=mrp*dic/100
#     sp=mrp-dp
#     return sp

# print(selling(2000,30))
# s1=selling(40000,50)
# s2=selling(400000,10)
# s3=selling(404000,34)

# total=s1+s2+s3
# print(total)

def emp_selaryee(basic,year):
    if year<2:
        bonus=basic*10/100
        final=basic+bonus
    elif year>=2 and year<=5:
        bonus=basic*15/100
        final=basic+bonus
    else:
        bonus=basic*20/100
        final=basic+bonus

    return final
print(emp_selaryee(2000,5))



