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
        
# class Solution(object):
#     def majorityElement(self, nums):
#         a={}
#         max_votes = 0
#         winner = None
#         for i in nums:
#             if i not in a:
#                 a[i]=1
#             else:
#                 a[i]+=1


#         for i in a:
#             if a[i] > max_votes:
#                 max_votes = a[i]
#                 winner = i

#         return winner

# t=Solution().majorityElement([8,8,7,7,7])
# print(t)


# def count_orders(customers):
#     order={}
#     for i in customers:
#         if i not in order:
#             order[i]=1
#         else:
#             order[i]+=1
#     return order

# result=count_orders(["Rahul", "Priya", "Rahul", "Amit", "Priya", "Rahul", "Amit"])

# for i,j in result.items():
#     print(f'''{i} = {j} order''')

# def find_duplicates(transaction_id):
#     non_dup=set()
#     visited = set()
#     for i in transaction_id:
#         if i not in non_dup:
#             non_dup.add(i)
#         else:
#              if i not in visited:
#                 visited.add(i)
#     return visited

# test=find_duplicates([101, 102, 103, 101, 104, 102, 105])
# print(f'Duplicate transactions: {test}')


# def check_inventory(inventory):
#     less_stock={}
#     total=0
#     for i,j in inventory.items():
#         total+=j
#         if j<5:
#             less_stock[i]=j

#     return less_stock,total

# test=check_inventory(inventory = {"Laptop": 5,"Mouse": 25,"Keyboard": 3, "Monitor": 8,"Headphones": 2})
# low_stoct,total=test

# print('Low Stock Products:')
# for i,j in low_stoct.items():
#     print(f'''{i}: {j} ''')
# print(f'Total Inventory Units: {total}')



# def analyze_sales(sales_data,prices_data):
#     total=0
#     highest=0
#     highest_product=''
#     for product in sales_data:
#         product_revenue=prices_data[product]*sales_data[product]

#         total+=prices_data[product]*sales_data[product]

#         if product_revenue>highest:
#             highest=product_revenue
#             highest_product=product
        
#     return total,highest,highest_product

        
# sales = {
#     "Laptop": 5,
#     "Mouse": 20,
#     "Keyboard": 10,
#     "Monitor": 4
# }

# prices = {
#     "Laptop": 50000,
#     "Mouse": 500,
#     "Keyboard": 1500,
#     "Monitor": 12000
# }
# test=analyze_sales(sales,prices)
# total,high_revenue,high_product=test

# print(f'''
# Total Revenue: ₹{total}
# Highest Revenue Product: {high_product}
# Product Revenue: ₹{high_revenue}
# ''')

        
# def analyze_customers(order):
#     total_spending={}
#     #{'Rahul': 4500, 'Priya': 8000, 'Amit': 2000, 'Sneha': 9500, 'Karan': 2500}

#     for name,shopping in order.items():
#         total=0
        
#         for i in shopping:
#             total+=i   
#         total_spending[name]=total
    
#     return  total_spending

# orders = {
#     "Rahul": [1200, 2500, 800],
#     "Priya": [5000, 3000],
#     "Amit": [700, 900, 400],
#     "Sneha": [4000, 3500, 2000],
#     "Karan": [1500, 1000]
# }
# test=analyze_customers(orders)
# total_spending = test


# total_revenue=0
# higest_amount=0
# higest_name=''
# greater={}
# print("Customer Spending:")
# for name, spend in total_spending.items():
#     total_revenue+=spend
#     if spend>5000:
#         greater[name]=spend
#     if spend>higest_amount:
#         higest_amount=spend
#         higest_name=name
#     print(f'{name} : ₹{spend}')

# print('High-Value Customers:')
# for n,s in greater.items():
#     print(f'{n} : ₹{s}')

# print(f'''
# Total Revenue: {total_revenue}
# Highest Spending Customer: {higest_name}
# Highest Spending: ₹{higest_amount}
# ''')




# def analyze_inventory(inventory):
#     total=0
#     low_stock={}
#     high_stock={}
#     highest=0
#     highest_product=''
#     for product,details in inventory.items():
#         quantity=details['quantity']
#         price=details['price']
#         total_value=price*quantity
#         total+=total_value
        

#         if quantity<5:
#             low_stock[product]=quantity

#         if quantity>10:
#             high_stock[product]=quantity

        
#         if total_value>highest:
#             highest=total_value
#             highest_product=product
            
    
#     return highest_product,highest,total,high_stock,low_stock

# inventory = {
#     "Laptop": {"quantity": 5, "price": 50000},
#     "Mouse": {"quantity": 25, "price": 500},
#     "Keyboard": {"quantity": 3, "price": 1500},
#     "Monitor": {"quantity": 15, "price": 12000},
#     "Headphones": {"quantity": 2, "price": 2000}
# }
# test=analyze_inventory(inventory)
# highest_product,highest,total,high_stock,low_stock=test

# print(f'''
# total inventory value : {total}
# product with the highest inventory value: {highest_product} : {highest}
# ''')

# print("-----High Stock Product-----")
# for product,value in high_stock.items():
#     print(f'''{product} : {value}''')

# print("-----Low Stock Product-----")
# for product,value in low_stock.items():
#     print(f'''{product} : {value}''')





# def analyze_employee_performance(employees):
#         target_achievement={}
#         greater_than_or_equal={}
#         highest_percentage=0
#         highest_name=''
#         total_percentage=0
#         count=0
        
#         for name,details in employees.items():
#                 sales=details['sales']
#                 target=details['target']

#                 achievement_percentage=sales/target*100
#                 total_percentage+=achievement_percentage
#                 count+=1
#                 target_achievement[name]=achievement_percentage

#                 if achievement_percentage>=100:
#                         greater_than_or_equal[name]=achievement_percentage


#                 if achievement_percentage>highest_percentage:
#                         highest_percentage=achievement_percentage
#                         highest_name=name

#         average_percentage=total_percentage/count
#         return target_achievement,greater_than_or_equal,highest_percentage,highest_name,average_percentage

# employees = {
#     "Rahul": {"sales": 50000, "target": 40000},
#     "Priya": {"sales": 70000, "target": 80000},
#     "Amit": {"sales": 30000, "target": 25000},
#     "Sneha": {"sales": 90000, "target": 60000},
#     "Karan": {"sales": 45000, "target": 45000}
# }
# test=analyze_employee_performance(employees)
# target_achievement,greater_than_or_equal,highest_percentage,highest_name,average_percentage=test

# print('Employee Achievement:')
# for name,achi in target_achievement.items():
#         print(f'{name} : {achi}%')

# print('\nTarget Achieved:')
# for name,achi in greater_than_or_equal.items():
#         print(f'{name} : {achi}%')

# print(f'''
# Highest Performer: {highest_name}
# Highest Achievement: {highest_percentage}%
# \nAverage Achievement: {average_percentage}%
# ''')



