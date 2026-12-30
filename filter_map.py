# Task 1: Product Price Analysis
prices = [250, 1200, 450, 3000, 800, 1500, 99, 2200, 650, 5000]

#  Use filter() to find products with prices greater than â‚¹1,000.
print(list(filter(lambda prices: prices>1000,prices)))

# Use filter() to find products with prices less than â‚¹500.
print(list(filter(lambda price: price<500, prices)))

#  Use map() to apply a 10% discount to every product price
print(list(map(lambda price: price+price*10/100, prices )))

# Use map() to convert every price into a string with the â‚¹ symbol.
print(list(map(lambda price: str(f"₹{price}"),prices)))

#  Use filter() and map() together to find products priced above â‚¹1,000 and apply a 15% discount to them.
print(list(map(lambda price: price+price*10/100,filter(lambda price: price>1000,prices))))

# Task 2: Student Marks Analysis
marks = [35, 78, 92, 28, 65, 40, 88, 19, 55, 73]

#  Use filter() to get students who passed (marks greater than or equal to 40).
print(list(filter(lambda mark: mark>=40,marks)))

# Use filter() to get students who failed (marks less than 40).
print(list(filter(lambda mark: mark<40,marks)))

#  Use map() to add 5 grace marks to every student.
print(list(map(lambda mark: mark+5,marks)))

#  Use map() to convert every mark into a percentage out of 100 after adding 5 marks.
print(list(map(lambda mark: (mark/100)*100,marks)))

#  Use both functions to select students who scored at least 60 and add 10 bonus marks.
print(list(map(lambda mark: mark+10,filter(lambda mark: mark>60,marks))))


# Task 3: Employee Salary Processing
salaries = [18000, 25000, 32000, 15000, 45000, 28000, 60000, 22000]

# Filter employees earning more than â‚¹25,000.
print(list(filter(lambda salarie: salarie>25000,salaries)))

# Filter employees earning less than â‚¹20,000.
print(list(filter(lambda salarie: salarie<20000,salaries)))

# Increase every employee's salary by 10% using map().
print(list(map(lambda salary: salary+salary*10/100,salaries)))

# Convert all salaries into annual salaries, assuming the given salaries are monthly.
print(list(map(lambda salary: salary*12,salaries)))

#  Filter employees earning more than â‚¹25,000 and calculate their annual salaries.
print(list(map(lambda salary: salary*12,filter(lambda salary: salary>25000,salaries))))


# Task 4: Product Inventory
products = ["laptop", "mouse", "keyboard", "monitor", "printer",
            "mobile", "tablet", "speaker"]

#  Filter product names containing more than six characters.
print(list(filter(lambda product: len(product)==6,products)))

# Filter product names starting with the letter m.
print(list(filter(lambda product:product.startswith('m'),products)))

#  Use map() to convert all product names into uppercase.
print(list(map(lambda product:product.upper(),products)))

#  Use map() to calculate the length of every product name.
print(list(map(lambda product:len(product),products)))

#  Filter products containing more than five characters and convert the selected names into uppercase.
print(list(map(lambda product:product.upper(),filter(lambda product: len(product)>5,products))))

