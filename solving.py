
# gcf of the number
# def  gcf(a:int,b:int):
#     mul=1
#     for i in range(1,min(a,b)):
#         if (a%i==0 and b%i==0):
#             mul=i



#remove duplicates in the array
# def remove_duplicate(a:list):
#     d=[]
#     for i in a:
#         if i not in d:
#             d.append(i)

#day2.py

# find wheather the given string is palidrom or not #
# def palidrom(a:str):
#     b=""
#     n=len(a)
#     for i in range(len(a)):
#         b+=a[n-i-1]


 
# gcf of the number
# def  gcf(a:int,b:int):
#     mul=1
#     for i in range(1,min(a,b)):
#         if (a%i==0 and b%i==0):
#             mul=i
#     return mul

# def lcm(a:int,b:int):
#     mul=1
#     for i in range(1,min(a,b)):
#             if (a%i==0 and b%i==0):
#                 mul=i
#     lcm1=(a*b)//mul
#     return lcm1

# def binary_to_decimal(a:int):
#     d=0
#     c=str(a)
    
#     for i in range(len(c)):
#         mul=int(c[i])*(2**(len(c)-i-1))
#         d+=mul
#     return int(d)

# def decimal_to_binary(a:int):
#     d=""
#     while(a>0):
#         c=a%2
#         d=str(c)+d 
#         a=a//2
#     return d

#remove duplicates in the array

# def remove_duplicate(a:list):
#     d=[]
#     for i in a:
#         if i not in d:
#             d.append(i)
#     return d 
# print(remove_duplicate([1,2,1,2,1,2,12]))

# def second_smallent_number_in_the_array(a:list):
#     l=float('-inf')
#     s=float('-inf')
#     for i in a:
#         if i>l:
#             s=l
#             l=i 
#         elif i>s and l!=l:
#             s=i 
#     return s
# print(second_smallent_number_in_the_array([1,2,3,4]))

# a=number of rows

# def pascal_triangle(a):
#     arr=[1]
#     print(arr)
#     i=1
#     while(i<a):
#         row=[1]
#         j=0
#         while(j<len(row)-1):
#             d=arr[j]+arr[j+1]
#             row.append(d)
#             j+=1
#         row.append(1)
#         print(row)
#         arr=row
#         i+=1
#     return 
# print(pascal_triangle(5))
    

#find wheather the given string is palidrom or not #
# def palidrom(a:str):
#     b=""
#     n=len(a)
#     for i in range(len(a)):
#         b+=a[n-i-1]
#     if b==a:
#         return "palidrom string"
#     else:
#         return "not a palidrom string"


#  TWO POINTER APPROACH

# def is_palindrome(s):
#     i=0
#     j=len(s)-1
#     while(i<j):
#         if (s[i]!=s[j]):
#             return False
#         else:
#             i+=1
#             j-=1
#     return True

# print(is_palindrome("madam"))   


# def substring(s):
#     ss=""
#     n=len(s)
#     i=0
#     while(i<n):
#         j=i
#         while (j<n):
#             ss+=s[j]
#             print(ss)
#             j+=1
#         ss=""    
#         i+=1
# print(substring("cat"))          




# def lar_substring(s):
#     ans = ""
#     n = len(s)
#     i = 0
#     while i < n:
#         ss = ""
#         j = i
#         while j < n:
#             if s[j] in ss:
#                 break
#             ss += s[j]
#             if len(ss) > len(ans):
#                 ans = ss
#             j += 1
#         i += 1
#     return ans
# print(lar_substring("acatban"))


# def largest_palindrome(s):
#     n = len(s)
#     ans = ""
#     for i in range(n):
#         for j in range(i, n):
#             sub = s[i:j+1]
#             if sub == sub[::-1]:
#                 if len(sub) > len(ans):
#                     ans = sub
#     return ans
# print(largest_palindrome("racecar"))

# Day - 16-12-26

# def move_zeroes_end(arr):
#     new_arr=[]
#     n=len(arr)
#     i=0
#     count=0
#     while(i<n):
#         if arr[i]!=0:
#             new_arr.append(arr[i])
#         else:
#             count+=1    
#         i+=1
#     for i in range(count):
#         new_arr.append(0)
#     return new_arr    
# print(move_zeroes_end([1,2,0,4,0,3,0])) 


# def move_zeroes_end_two_pointer(arr):
#     n=len(arr)
#     i=0
#     while(i<n and arr[i]!=0):
#         i+=1
#     j=i+1     
#     while (j<n and arr[j]==0):
#         j+=1
#     while (j<n):
#         temp=arr[i]
#         arr[i]=arr[j]
#         arr[j]=temp
#         while(i<n and arr[i]!=0):
#             i+=1
#         while (j<n and arr[j]==0):
#             j+=1
#     return arr 
# print(move_zeroes_end_two_pointer([1,2,0,4,0,3,0]))            
        

def move_zeroes_nested_looops(arr):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if(arr[j]!=0 and arr[i]==0):
                arr[i],arr[j]=arr[j],arr[i]
    return arr
print(move_zeroes_nested_looops([1,2,0,0,4,0,3,0]))                           


# Trapping rain water 

def trap_rain(arr):
    left=0
    right=len(arr)-1
    left_max=0
    right_max=0
    ans=0
    while left < right:
        if arr[left] < arr[right]:
            left_max=max(left_max,arr[left])
            ans+=left_max-arr[left]
            left+=1
        else:
            right_max=max(right_max,arr[right])
            ans+=right_max-arr[right]
            right-=1
    return ans
print(trap_rain([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))