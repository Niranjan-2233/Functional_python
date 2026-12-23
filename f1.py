# def per_cal():
#     obt=int(input("Enter bot marks: "))
#     total=int(input('Enter total marks: '))
#     per=(obt/total)*100
#     print(per)

# per_cal()
# def two_num(num1,num2):
#     # num1=int(input("Enter 1st number: "))
#     # num2=int(input("Enter 2nd number: "))
#     ad=num1+num2
#     sub=num1-num2
#     mult=num1*num2
#     div=num1/num2
#     print(f'''
# Addition of {num1} & {num2} : {ad}
# subtaction of {num1} & {num2} : {sub}
# Multiplaction of {num1} & {num2} : {mult}
# division of {num1} & {num2} : {div}
# ''')
# two_num(3,4)

# def area(l,w):
#     ar=l*w
#     print(ar)
# area(3,5)

# def average(n1,n2,n3):
#     avg=(n1+n2+n3)/3
#     print(avg)
# average(10,11,12)

# def maximum(n1,n2):
#     if n1>n2:
#         print(f"{n1} is grater than {n2}")
#     else:
#         print(f"{n2} is grater than {n1}")
# maximum(2,3)

# def min(n1,n2):
#     if n1<n2:
#         print(f"{n1} is smaller than {n2}")
#     else:
#         print(f"{n1} is smaller than {n2}")


# def intrest(p,r,t):
#     s=(p*r*t)/100
#     print(s)
# intrest(200000,5,4)

# def lent(word):
#     count=0
#     for i in word:
#         count+=1
#     print(count)
# lent('niranjan')

# def string(number):
#    num=[]
#    total=0
#    for i in number:
#       num.append(int(i))
#    for n in num:
#       total+=n 
#    print(f"total: {total}" )
# #    print(num)

# string('123')
   
# def counter(word,find):
#     count=0
#     for i in word:
#         if i==find:
#             count+=1
#     print(count)
# counter('niranjan','n')
        

def sent_count(space):
    count=0
    for i in space:
        if i==' ':
            count+=1
    print(count)

sent_count('python programming language')
    
    
   
