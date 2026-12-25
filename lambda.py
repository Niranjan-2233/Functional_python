# print((lambda n1,n2: n1+n2)(2,3))
'''
lambda function is single line function
it define using lambda keyword
it is use to perform simple operation
lambda function is ananomus(no namaae required)
syntax: variable:operation (call)
when we asign a variable then it not a ananomus
'''

# print((lambda h,b:h*b )(20,10))

# avg=(lambda n1,n2,n3:n1+n2+n3/3)
# print(avg(22,33,44))

# check=(lambda num:"even" if num%2==0 else "odd")
# print(check(3))

# a=(lambda num :"positive" if num>0 else "negative")
# print(a(42))

# c=(lambda num:True if num%10==0 else False)
# print(c(10))

# lambda salary,exp : salary+salary*10/100 if exp<2 else 


# higher order function
# def square(num):
#     return num**2

# def cube(num):
#     return num**3

# def sum_sq_cub(fun,num1,num2):
#     result=fun(num1)+fun(num2)
#     return result

# print(sum_sq_cub(square,3,4))

'''
filter: FIlter the itrable using function 

# Whitout lambda 
number=[-1,2,3,-4,5,6,-7,8,-9]
def check(num):
    if num>0:
        return True
    else:
        return False

print(filter(check,number)) #<filter object at 0x000002EDBBDB0130> 
print(list(filter(check,number)))
'''

# number=[-1,2,3,-4,5,6,-7,8,-9]
# print(list(filter(lambda num: num>0,number)))

# a=[20,312,32,60,70,40,35]
# print(list(filter(lambda num: num%5==0,a)))

# number=[1,2,3,4,5,6,7,8,9]
# print(list(filter(lambda num:num%2==0,number)))

# student=['harish','varun','abhijit','akash']
# print(list(filter(lambda s: s[0]=='a',student)))

'''
map()
'''
# price=[100,200,3000,400,5000]
# print(list(map(lambda price: price*10/100,price)))

salary=[20000,40000,70000,300000]
print(list(map(lambda salary: salary+salary*15/100,salary)))


