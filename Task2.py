'''
1. String Character Analyzer
   
   Create a function that accepts a string and counts uppercase letters, lowercase letters, digits, spaces and special characters separately.
   
   Input: "PyThon 123@Data"
   
   Expected output:
   Uppercase: 4
   Lowercase: 7
   Digits: 3
   Spaces: 1
   Special Characters: 1
'''


def char_analyzer(string):
    upper=0
    lower=0
    digits=0
    space=0
    specil=0
    for i in string:
        if i.isdigit():
            digits+=1
        elif i.isupper():
            upper+=1
        elif i in "!@#$%^&*()<>":
            specil+=1
        elif i.islower():
            lower+=1
        else:
            space+=1
    return upper, lower, digits, space,specil

word=input("Enter char: ")
result=char_analyzer(word)
print(result)


'''
2. Sales Performance Analyzer
   
   Create a function that accepts a list of monthly sales values and returns the total sales, average sales, highest sales and lowest sales without using sum(), max() or min().
   
   Input: [25000, 40000, 18000, 55000, 32000]
'''
def sales(number):
    count=0
    high=number[0]
    low=number[0]
    total=0
    for i in number:
        count+=1
        total+=i
        if i>high:
            high+=i
        elif i<low:
            low=i
    avg=total/count
    return count,high,low,total,avg

num=list(map(int,input("Enter the number of list: ").split()))
result=sales(num)
print(result)


'''3. Duplicate Element Finder
   
   Create a function that accepts a list of numbers and returns a new list containing only the duplicate values, without repeating any value in the result.
   Input: [10, 20, 10, 30, 40, 20, 50, 10]
   Expected output: [10, 20]
   Do not use set().
   ''' 
def dup(numbers):
    l=[]
    s=[]
    sa=[]
    for i in numbers:
        if i not in l:
            l.append(i)
        else:
            s.append(i)
    for i in s:
        if i not in sa:
            sa.append(i)
    return(sa)
print(dup([10, 20, 10, 30, 40, 20, 50, 10]))



'''
 Password Strength Checker
   
   Create a function that accepts a password and checks whether it satisfies all the following conditions:
   - Minimum 8 characters
   - At least one uppercase letter
   - At least one lowercase letter
   - At least one digit
   - At least one special character
   Return whether the password is valid or invalid.
'''

def password(safe):
    char=0
    upper=0
    lower=0
    digit=0
    specaial=0
    minimum=0
    for i in safe:
        char+=1
        if i.isupper():
            upper=1
        elif i.islower():
            lower=1
        elif i.isdigit():
            digit=1
        else:
            specaial=1
    if char>=8:
        minimum=1
    if upper==1 and lower==1 and digit==1 and specaial==1 and minimum==1:
        return 'valid password'
    else:
        return 'Invalid password'
print(password('Niranjan1234'))



'''
 Number Series Analyzer 
   Create a function that accepts a positive integer and calculates the sum of its even digits, sum of its odd digits and total number of digits. 
   Input: 5836241
   Expected output:
   Sum of Even Digits: 12
   Sum of Odd Digits: 17
   Total Digits: 7
'''

def series(number):
    num=str(number)
    even=0
    odd=0
    count=0

    for i in num:
        count+=1
        if int(i)>0:
            if  int(i)%2==0:
                even+=int(i)
            elif int(i)%2==1:
                odd+=int(i)

    return even,odd,count

print(series(123455))
        

