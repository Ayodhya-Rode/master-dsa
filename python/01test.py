#  PVM => convert code to byte code

# string = "hello ji"

### indexing

# print(string[0])
# print(string[-1])

# slicing

# print(len(string))
# print(string[0:len(string):1])                      #hello ji
# print(string[0:len(string)-1:1])                   #hello j
# print(string[0: 4 :1])
# print(string[0: 4 :2])

# type conversion

# a = "12"
# print(a,type(a))
# a= int(a)
# print(a, type(a))

# a = 22
# print(a/2)                # 11.0 float result not int


# print(bool(0))
# print(bool(0.0))
# print(bool(0.1))
# print(bool(""))
# print(bool([]))
# print(bool({}))
# print(bool(()))


# name = "guest"
# print(f"hello {name}")


# print(10/2)
# print(10//2)
# print(15/2)
# print(15//2)
# print(2**1)
# print(2**2)
# print(2**3)
# print(2**4)
# print(2**5)

# print(True and False)
# print(126>130)
# print((456 ==456) != (235!=236))
# print(12<10 or 45 ==56 or 69>70 or 15 !=13)
# print(0 and False)



#  conditional statements

# num1 = input("enter 1st number :  ")
# num2 = input("enter 2nd number : ")

# if num1> num2:
#     print(f"{num1} is greater than {num2}")

# else:
#     print(f"{num2} is greater than {num1}")



# gender = input("gender :  (m /f)")

# if gender== 'm' or gender =="M":
#     print("Good morning sir...")

# elif gender == 'f' or gender == "F":
#     print("Good morning mam...")

# else :
#     print("gender not specified.... sorry")


# num =int( input("give your number: "))

# if num %2 ==0:
#     print(f"{num} is even")

# else : 
#     print(f"{num} is odd")



# name = input(" your name: ")
# age = int(input("your age : "))

# if age>=18:
#     print(f'hello {name}! your can vote')

# else:
#     print(f"hello {name}! your can't vote, you can vote after {18-age} years")


# year = int(input("enter year"))

# if year %100== 0 and year % 400== 0:
#     print("leap year")
# elif year %100 !=0 and year %4 ==0:
#     print("leap year")
# else:
#     print("not leap year")

# --------------------------------------------------------------------------------------------------------------

# For Loop

# Q.  Accept an integer and Print hello world n times

# n = int(input("enter random number to proceed : "))

# for i in range(1,n+1,1):
#     print(" hello world ")


# Q.  Print natural number up to n

# n = int(input("enter random number to proceed : "))

# for i in range(1,n+1,1):
#     print(i)


# n = int(input("enter random number to proceed : "))
# sum= 0
# for i in range(1,n+1,1):
#     sum += i
#     # print(i)

# print(sum)


# Q.  Reverse for loop. Print n to 1

# n= int(input("give number:  "))

# for i in range(n,0,-1):
#     print(i)


# Q.  Take a number as input and print its table

# n= int(input("your number : "))

# for i in range(1,11,1):
#     print(f"{n} * {i}  = {n * i}")


# Q.  Sum up to n terms

# n= int(input("enter  number : "))

# sum = 0
# for i in range(1,n+1,1):
#     sum += i

# print(sum)


# Q. Factorial of a number

# n = int(input(" give number : "))

# fact = 1

# for i in range(1,n+1,1):
#     fact *= i

# print(fact)


# Q.  Print the sum of all even & odd numbers in a range separately

# n = int(input("give ranger:  "))

# even = 0
# odd = 0

# for i in range(n+1):
#     if  i%2== 0:
#         even+=i
#     else:
#         odd+= i

# print(f" sum of even is {even}")
# print(f" sum of odd is {odd}")


# Q. Print all the factors of a number

# n = int(input(" enter number to find factors : "))

# for i in range(1,n+1,1):
#     if n % i == 0:
#         print(i)

#  only perfect work for odd not even, then for even?

# n = int(input(" enter number to find factors : "))
# for i in range(1,int((n+1)/2),1):
#     if n % i == 0:
#         print(i)
# print(n)


# Q. Accept a number and check if it a perfect number or not. 

# n = int(input(" enter number to find factors : "))
# sum = 0

# for i in range(1,n):
#     if n %i == 0:
#         sum += i

# if sum == n :
#     print( f"{n} is perfect number")
# else:
#     print( f"{n} is not a perfect number")


# Q.  Check wether the number is prime or not

# n = int(input(" enter number to find factors : "))

# for i in range( 2, n  ) :
#     if n % i == 0 :
#         print(f" {n} is not prime")
#         break
# else :
#         print(f"{n}is prime")



# n = int(input(" enter number to find prime : "))
# prime = True

# for i in range(2, n):
#     if n % i == 0 :
#         prime = False
#         break

# if prime :
#     print(" is prime")
# else :
#     print(" not prime")


# Q. Reverse a string without using in build functions.

# s = "abcd"      #dcba
# n= ""
# for i in range(len(s)-1, -1, -1):
#     n = n + s[i]

# print(n)

# Q. Check string is Pallindrome or not

# n = input(" your string :  ")
# new = ""

# for char in range(len(n)-1, -1,-1):
#     new = new +  n[char]

# if n == new :
#     print(f"{n} is palindrome")

# else: 
#     print(f"{n} not palindrome")


# Q. Count all letters, digits, and special symbols from a given string 

# str1 = "P@#yn26at^&i5ve" 

# chars = 0
# digits = 0
# symbols = 0

# for count in range(0,len(str1)):
#     if str1[count].isalpha():
#         chars += 1
#     elif str1[count].isdigit():
#         digits +=1
#     else :
#         symbols +=1

# print(f"chars are {chars}")
# print(f"digits are {digits}")
# print(f"symbols are {symbols}")

#---------------------------------------------------------------------------------------

# while loop questions

# Q. Separate each digit of a number and print it on the new line

# n = 121
# n = int(input("input number: "))

# while n > 0 :
#     print( n%10)
#     n = n // 10

# Q.  Accept a number and print its reverse
 
# n = int(input(" enter you number : ")) 

# rev = 0
# while n> 0 :
#     rev = rev * 10 +  n % 10 
#     n = n // 10

# print( rev )

# Q. Accept a number and check if it is a pallindromic number 

# n = int(input(" enter you number : "))
# copy = n
# rev = 0

# while n> 0 :
#     rev = rev * 10 +  n % 10 
#     n = n // 10

# if copy == rev :
#     print(f" {copy} is palindrome")

# else: 
#     print(f" {copy} is not a palindrome")

#  Q.  Create a random number guessing game with python

# import random

# num = random.randint(1,10)

# tries = 0

# while True :
#     guess = int(input("guess number in between 1 to 10 : "))

#     if guess == num :
#         tries += 1
    #     print(f"your are right, number is {num} and you guess it in {tries} tries")
    #     break

    # elif guess > num :

    #     tries += 1
    #     print(f"too high and you guess it in {tries} tries")

    # elif guess < num :
    #     tries += 1
    #     print(f"to low and you guess it in {tries} tries")

    # else :
    #     tries += 1
    #     print(f"not in range of 1 to 10 and you guess it in {tries} tries")

#  ---------------------------------------------------------------------------------------------------------



