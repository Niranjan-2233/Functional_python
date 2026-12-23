# positional argument
# positional argument use using a given value to argument
# paremeter=argument
# def full_name(fn,mn,ln):
#     print(f"{fn} {mn} {ln}")
# full_name('niranjan','somnath','waman')

# keyword argument
# keword argument will use using a parameter name 
# def full_name(fn,mn,ln):
#     print(f"{fn} {mn} {ln}")
# full_name(fn='niranjan',mn='somnath',ln='waman')

# def number(num):
#     if num%2==0:
#         print("Even number")
#     else:
#         print("odd numbar")
# number(4)

# def number(num):
#     for i in num:
#         if i%2==0:
#             print(f"print {i} is even")
#         else:
#             print(f"print {i} is odd")

# number(num=[1,2,3,4,5,6])

# def number(num):
#     # n=[]
#     t=0
#     for i in range(num):
#         if num%i==0:
#             t=+i
#     if num==t:
#         print("is perfect")
#     else:
#         print("is not perfect")

# def amstrong(num):
#     a=str(num)
#     l=[]
#     sum=0
#     for i in a:
#         z=int(i)**3
#         l.append(z)
#     for z in l:
#         sum+=z

#     if num==sum:
#         print("in amstrong")
#     else:
#         print("not amstrong")
# amstrong(153)

# # Default argument
# def details(name,age,city="Ahilynagar"):
#     print(f"""
# name: {name}
# age: {age}
# city: {city}
# """)
# details(name="Niranjan Waman",age=21)
# details(name="Niranjan Waman",age=21,city="Pune")

# arbitary argument:-
# 1.positional arbitary argumnet:- is use to take a multiple number of positional argument
# def number(*num):
#     total=0
#     for i in num:
#         total+=i
#     print(total) #tuple
# number(1,2,3)

# 2.keyword arbitary argumnet is use to take a multiple number of keyword argument, the return type is dictionary

def details(**kwarbty):
    print(kwarbty)
details(name='niranjan',age=21,city='Anagar') 
