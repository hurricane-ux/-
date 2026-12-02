
import math as m
import json
import os


# print("hello,world")
# name1="Alice"
# print(f"Hello, {name1}!")
# print(f"{name1}")
# #is my first python progrom.
# print(f"Pi is approximately {m.pi}")
# name2="Bob"
# print(f"Hello, {name2}!")
# print(f"Hello, {name1} and {name2}!")
# first_name="alice"
# last_name="Smith"
# full_name=f"{first_name} {last_name}"
# print(f"Hello, {full_name}!")
# print("Hello, " + first_name.capitalize() + " " + last_name)
# days_in_a_year=365
# print(f"There are {days_in_a_year} days in a year.")

# from datetime import datetime

# current_date = datetime.now()
# print(f"the current date is {current_date}")
# from datetime import timedelta
# one_day =timedelta(days=21)
# future_date = current_date + one_day
# print(f"the future date is {future_date}")
# birthday =input("when is your birthday?(mm/dd/yyyy): ")
# #异常处理
# try:
# 	birthday_date = datetime.strptime(birthday, "%m/%d/%Y")
# 	print(f"your birthday is {birthday_date}")
# except ValueError:
# 	print("Invalid date format. Please use mm/dd/yyyy.")
# 	birthday_date = None
# 	#用空值判断 -false
# if birthday_date:
# 	previous_day=current_date -birthday_date
# 	print(f"the previous day is {previous_day}")
# #in=or+or+or
# province =input("your province is:")
# if province in('Ontatio','Quebec','Nova Scotia'):
# 	print(f"you are from {province}")
# else:
# 	print("you are not from the specified provinces")
# names = ["Alice", "Bob", "Charlie"]
# names.append("David")
# print(f"Names list: {names}")
# print(f"First name: {names[0]}")
# #子数组
# presenters = names[0:2]
# print(f"Presenters: {presenters}")
# person = {}
# person['First Name'] = 'TIM'
# person['Last Name'] = 'Johnson'
# print(f"person: {person['First Name']}")
# person['First Name']= 'Timothy'
# print(f" person: {person['First Name']}")
# print(f"person:{person}")
# for name in range(0,2):
#     print(f"Hello, {names[name]}!")
#     #导入模块addtion
#     from addtion import addtion
# sum = addtion(5,3)
# print(f"The sum of 5 and 3 is: {sum}")
# data = {"name": "余大少爷"}
# #打开文件

# with open("data.json", "w", encoding="utf-8") as f:
#     json.dump(data, f)
# os_vision =os.getenv("OS")
# print(f"the os vision is {os_vision}")


print("=" * 40)
print("错误版本（没 wrapper）")
print("=" * 40)

def log_it_bad(func):
    print(f"调用了 {func.__name__}")   # 这行在 @log_it 时就执行
    func()                             # 立刻执行原函数
    print("执行完毕")
    return func

@log_it_bad
def greet_bad():
    print("Hello,world")

# 注意：上面没有调用 greet_bad()，但运行时会自动输出
# 这就是"立即执行"——@log_it_bad 的时候，函数就被调用了

print()
print("=" * 40)
print("正确版本（有 wrapper）")
print("=" * 40)

def log_it_good(func):
    def wrapper():
        print(f"调用了 {func.__name__}")
        func()
        print("执行完毕")
    return wrapper     # 返回 wrapper 函数本身，不执行

@log_it_good
def greet_good():
    print("Hello,world")

# 上面 @log_it_good 时什么都不输出
# 必须主动调用才会执行：
print("下面是主动调用 greet_good() 的结果：")
greet_good()