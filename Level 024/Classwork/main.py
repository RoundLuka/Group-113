# define - განსაზღვრა

# ფუნქცია წარმოადგენს ხელახლა გამოყენბად კოდის ერთობლიობას

# ფუქნციის შექმნის ნაბიჯები:
# 1. def 
# 2. ფუნქციის სახელი (თქვენ რაც გინდათ)
# 3. (პარამეტერები)
# 4. ორწერტილი (:)
# 5. კოდის ბლოკი რომელიც უნდა იყოს ინდეტირებული

# name არის პარამეტრი
# def greetings(name):
#     print("Welcome " + name)
#     print("Have a nice day")

# greetings("Luka")

# print("Hi")

# greetings("Erekle")
# def add_nums(x, y):
#     print(x + y)

# print("Function starting")
# add_nums(2, 3)

# ჩვენ მიერ ნასწავლი ფუნქციები:
# type()
# range()
# print()
# input()
# int()
# str()
# float()

# def welcome():
#     for i in range(10):
#         print(i)

# welcome()
# welcome()

# პარამეტერები: a, b
# def fullname(a, b):
#     print(a + " " + b)

# # არგუმენტები: "Luka", "Gurgenidze"
# fullname("Luka", "Gurgenidze")
# a="Luka"



# def multiply(a, b):
#     print(a * b)

# multiply(2, 3)

"""2)
შემდეგ კი დაწერეთ ფუქნცია რომელიც მიიღებს სიას და დაბეჭდავს ამ სიის ყველა ელემენტის ჯამს. გამოიძახეთ ეს ფუნქცია და გაეცით მინიუმ 5 ელემენტიანი სია"""

# def add_elements(nums):
#     total = 0
#     for num in nums:
#         total += num
#     print(total)

# add_elements([3, 1, 5, 7])

# len - length

# length = len([3, 1, 5, 22, "twertyw", True, 4, 5.1, 5])
# print(length)



# def manual_sum(arr):
#     total = 0
#     for num in [arr]:
#         total += num
#     print(total)

# შექმენი ფუნქცია multiply_all რომელიც მიიღებს სიას
# და დააბრუნებს სიის ყველა ელემენტს გადამრავლებულს
# def multiply_all(nums):
#     product = 1
#     for num in nums:
#         product *= num
#     print(product)

# multiply_all([5, 1, 6, 3])

# def manual_len(arr):   

# შექმენი ფუნქცია სახელად manual_sum რომელიც მიიღებს სიას
# და სიის ყველა ელმენტს შეკვრიბას ჩაშენებული sum ფუნქციის გარეშე

# sum_list( [4, 3, 7, 2] ) # 16
#   index: 0  1  2  3             4

# count = 0
# for name in ["Nerse", "Gigi", "Andria", "Mate"]:
#     count += 1

# print(count)

# იპოვე სიაში საძიებო ელემენტის ინდექსი

# შექმენი ფუნქცია find_index რომელიც მიიღებს 2 პარამეტრს:
# list (სიაა) და target საძიებო რიცხვს. თქვენი ამოცანაა დააბრუნოთ
# სიაში პირველი შემხვდრი საძიებო ელემენტის ინდქესი
# needle in haystack
def find_index(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            print(i)
# Test Cases
find_index([5, 1, 5, 2, 7, 9, 9, 9], 7) # 4
find_index([5, 1, 5, 2, 7, 9, 9, 9], 2) # 3

def add(x, y):
    print(x + y)

def manual_sum(arr):
    total = 0
    for num in [arr]:
        total += num
    print(total)
def find_index(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            print(i)
def multiply_all(nums):
    product = 1
    for num in nums:
        product *= num
    print(product)