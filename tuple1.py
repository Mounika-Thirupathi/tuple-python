# 1. Create a tuple with 5 elements and print it.
# def fun():
#     s=(1,2,3,4,5)
#     return s
# print(fun())

# 2. Access the third element of a tuple
# def fun(s,e):
#     if 0<=e<=len(s):
#         return s[e]
#     else:
#         return "index out of range"
# s=tuple(map(int,input("enter a tuples:").split()))
# e=int(input("enter a element:"))
# print(fun(s,e))

# 3. Slice a tuple to get the first 3 elements.
# def fun(s):
#     return s[:3]
# s=tuple(map(int,input("enter a tuples:").split()))
# print(fun(s))

# 4. Check if an item exists in a tuple.
# def fun(s,e):
#     if e in s:
#         return "true"
#     else:
#         return "false"
# s=tuple(map(int,input("enter a tuples:").split()))
# e=int(input("enter a element:"))
# print(fun(s,e))

# 5. Concatenate two tuples.
# def fun(s1,s2):
#     return s1+s2
# s1=tuple(map(int,input("enter a tuples:").split()))
# s2=tuple(map(int,input("enter a tuples:").split()))
# print(fun(s1,s2))

# 6. Repeat a tuple three times.
# def fun(s):
#     for i in range(len(s)):
#         print(s)
# s=tuple(map(int,input("enter a tuples:").split()))
# fun(s)

# 7. Find the length of a tuple.
# def fun(s):
#     return len(s)
# s=tuple(map(int,input("enter a tuple:").split()))
# print(fun(s))

# 8. Convert a list into a tuple.
# def fun(l):
#     return tuple(l)
# l=list(map(int,input("enter a list:").split()))
# print(fun(l))

# 9. Convert a tuple into a list.
# def fun(s):
#     return list(s)
# s=tuple(map(int,input("enter a tuple:").split()))
# print(fun(s))

# 10. Find the index of an element in a tuple.
# def fun(s,e):
#     for i in range(len(s)):
#         if s[i]==e:
#             return i
# s=tuple(map(int,input("enter a tuple:").split()))
# e=int(input("enter a number:"))
# print(fun(s,e))

# 11. Count occurrences of an element in a tuple.
# def fun(s):
#     seen={}
#     for i in s:
#         if i in seen:
#             seen[i]+=1
#         else:
#             seen[i]=1
#     return seen
# s=tuple(map(int,input("enter a tuple:").split()))
# print(fun(s))

# 12. Create a nested tuple and access inner elements.
# s=((1,2,3),(4,5,6))
# def fun():
#     for i in s:
#         for j in i:
#             print(j)
# fun()

# 13. Iterate through a tuple using a loop.
# def fun(s):
#     for i in s:
#         print(i)
# s=tuple(map(int,input("enter a tuple:").split()))
# fun(s)

# 14. Find the max and min values in a numeric tuple.
# def fun(s):
#     mi=ma=s[0]
#     for i in s:
#         if i>ma:
#             ma=i
#         else:
#             mi=i       
#     return mi,ma
# s=tuple(map(int,input("enter a tuple:").split()))
# print(fun(s))

# 15. Sort elements of a tuple (convert and sort).
# def fun(s):
#     if not s:
#         return []
#     mid_index = len(s) // 2        
#     mid_value = s[mid_index]           
#     less = []
#     equal = []
#     greater = []    
#     for i in s:
#         if i < mid_value:
#             less.append(i)
#         elif i > mid_value:
#             greater.append(i)
#         else:
#             equal.append(i)
#     return less + equal + greater
# s = tuple(map(int, input("enter a tuple: ").split()))
# print(fun(s))

# 16. Create a tuple of even numbers using range().
# n=50
# s=tuple(x for x in range(1,n+1) if x%2==0)
# print(s)

# 17. Merge tuples of equal length into pairs.
# def fun(t1, t2):
#     if len(t1) != len(t2):
#         return "Tuples must be of equal length"
#     return tuple(zip(t1, t2))
# t1 = tuple(map(int, input("Enter first tuple: ").split()))
# t2 = tuple(map(int, input("Enter second tuple: ").split()))
# print(fun(t1, t2))

# 18. Swap values of two variables using a tuple.
# def fun(a, b):
#     a, b = b, a 
#     return a, b
# x = int(input("Enter first value: "))
# y = int(input("Enter second value: "))
# print(fun(x, y))

# 19. Unpack a tuple into variables.
# def fun(t):
#     a, b, c = t 
#     return a, b, c
# t = tuple(map(int, input("Enter three numbers: ").split()))
# print(fun(t))

# 20. Check if all elements in a tuple are integers.
# def fun(t):
#     return all(isinstance(i, int) for i in t)
# t = tuple(eval(input("Enter tuple element: ")))
# print(fun(t))
