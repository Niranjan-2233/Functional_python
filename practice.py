# def romanToInt(s):
#     roman = {
#     "I": 1, "V": 5, "X": 10,
#     "L": 50, "C": 100, "D": 500, "M": 1000
#     }
#     total = 0
#     for i in range(len(s)-1):
#         if roman[s[i]] < roman[s[i+1]]:
#             total -= roman[s[i]]
#         else:
#             total += roman[s[i]]
#     total += roman[s[-1]]
#     print(total)

# romanToInt(s='III')

# class Solution(object):
#     def lengthOfLongestSubstring(self, s):
#         a=set(s)
#         count=0
#         for i in a:
#             count+=1
#         return count
# # solution=Solution()
# print(Solution().lengthOfLongestSubstring("pwwkew"))

# class Solution(object):
#     def isPalindrome(self, x):
#         a=str(x)
#         r=a[::-1]
#         if a==r:
#             return True
#         else:
#             return False
# print(Solution().isPalindrome(x=1011))


# print(123//10)

# def checkduplicate(num):
#     t=[]
#     for i in num:
#         if i not in t:
#             t.append(i)
#     if t==num:
#         return True
#     else:
#         return False
# print(checkduplicate([1,2,3,4,4]))

# class Solution(object):
#     def containsDuplicate(self, nums):

#         t = []

#         for i in nums:
#            if i not in t:
#                t.append(i)
#             #    print(t)

#         if nums == t:
#             return False
#         elif nums !=t:
#             return True
# t=Solution().containsDuplicate([1,2,3,4,4])
# print(t)

# def calculator(num1,num2):
#     sum=num1+num2
#     sub=num1-num2
#     div=num1/num2
#     mul=num1*num2

#     return sum,sub,div,mul

# print(calculator(2,2))

# def sq_cu(num):
#     square=num**2
#     cube=num**3
#     return square,cube

# print(sq_cu(1))


# def remove(s):
#     c=''
#     for i in s:
#         if i.isalpha():
#             c=c+i
#     return c
# print(remove('python1234'))

# def count_car(char):
#     result={}
#     for i in char:
#         if i not in result:
#             result[i]=1
#         else:
#             result[i]+=1
#     return result

# print(count_car('niranjanwaman'))



# class Solution(object):
#     def threeSum(self, nums):
#         nums.sort()
#         result = []

#         for i in range(len(nums)):

#             # Skip duplicate starting values
#             if i > 0 and nums[i] == nums[i - 1]:
#                 continue

#             left = i + 1
#             right = len(nums) - 1

#             while left < right:
#                 total = nums[i] + nums[left] + nums[right]

#                 if total == 0:
#                     result.append([nums[i], nums[left], nums[right]])

#                     left += 1
#                     right -= 1

#                     # Skip duplicate left values
#                     while left < right and nums[left] == nums[left - 1]:
#                         left += 1

#                     # Skip duplicate right values
#                     while left < right and nums[right] == nums[right + 1]:
#                         right -= 1

#                 elif total < 0:
#                     left += 1

#                 else:
#                     right -= 1

#         return result


# test = Solution().threeSum([-1, 0, 1, 2, -1, -4])
# print(test)


# 344
class Solution(object):
    def Revers(self,s):
        left=0
        right=len(s)-1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1

        return s
test=Solution().Revers(["h", "e", "l", "l", "o"])
print(test)