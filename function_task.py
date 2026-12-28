# def vowels(sentence):
#     count=0
#     for i in sentence:
#         if i in 'aeiou':
#             count+=1
#     return count

# print(vowels('a'))

# def duplicate(l):
#     z=[]
#     for i in l:
#         if i not in z:
#             z.append(i)
#     return z
# print(duplicate([1,1,2,3,4,5,6,5,6,6,]))     

# def tot_avg(num_list):
#     # avg=0
#     total=0
#     count=0
#     for i in num_list:
#         total+=i
#         count+=1
#     avg=total/count
#     return total, avg

# print(tot_avg([1,2,3]))


# def largest(num):
#     largest=num[0]
#     for i in num:
#         if i>largest:
#             largest+=i
#     return largest
# print(largest([1,2,3]))

# def largest(a,b,c):
#     high=0
#     if a>=b and a>=c:
#         return  a
#     elif b>=a and b>=c:
#         return b
#     else:
#         return c
# print(largest(1,2,3))

def string(word):
    rev_str=''
    for i in word:
        rev_str=i+rev_str
    return rev_str

print(string('niranjan'))