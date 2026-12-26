# def calculate_salary(name,salary):
#     annual_salary=salary*12
#     bonus=annual_salary*10/100
#     final_annual=annual_salary+bonus
#     return name,final_annual

# Employee_1=calculate_salary("niranjan",20000)
# Employee_2=calculate_salary("harshad",40000)
# Employee_3=calculate_salary("harshad",70000)

# print(Employee_1)
# print(Employee_2)
# print(Employee_3)

# def calculate_student_result(name,sub1,sub2,sub3):
#     total=sub1+sub2+sub3
#     percentage=(total/300)*100
#     return name,total,percentage
# student=calculate_student_result('niranjan',40,60,70)
# name,total,p1=student
# print(f'''
# Student: {name}
# Total: {total}
# Percantage: {p1:.2f}%
# ''')

# def analyze_orders(product):
#     total=0
#     higest=product[0]
#     lowest=product[0]
#     thousand_count=0
#     for i in product:
#         total+=i
#         if i>higest:
#             higest=i
#         elif i<lowest:
#             lowest=i
#     for j in product:        
#             if j>1000:
#                 thousand_count+=1
#     return total,higest,lowest,thousand_count
# result=analyze_orders([450, 1200, 300, 850, 2000, 650])
# total,lowest,higest,thousand_count=result
# print(f'''
# Total: {total}
# Lowest: {lowest}
# Higest: {higest}
# Thousand count: {thousand_count}
# ''')
        
class Solution(object):
    def majorityElement(self, nums):
        a={}
        max_votes = 0
        winner = None
        for i in nums:
            if i not in a:
                a[i]=1
            else:
                a[i]+=1


        for i in a:
            if a[i] > max_votes:
                max_votes = a[i]
                winner = i

        return winner

t=Solution().majorityElement([8,8,7,7,7])
print(t)





        

