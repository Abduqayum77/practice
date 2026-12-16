''' FUNCTIONS
  (1) DEFINE vs CALL
  (2) Parametr vs Argument
  (3) Keyword & Default arguments
  (4) Scope
'''

print("===== DEFINE (parameter) vs CALL (argument) =====")
# build in function > print() type()
# Function - resuable block of code!
# Instead of block {} in JAVA, Python uses indentation!

# DEFINE - build (parameter)


def greet(a):    # void function
    print(f"How do you do, {a}")


def greeting(b):
    print(f"greeting is executed")
    return f"Hi {b}"


# CALL - execute (argument)
result1 = greet('Steve')
# result1 None (in JavaScript -> "Undefined") boladi chunki void function hech qanday qiymat qaytarmaydi
print("result1", result1)

result2 = greeting('Martin')
print("result2", result2)


print("===== Keyword vs Default arguments =====")

# DEFINE


def give_great(name, age=28):  # Default argument (given to age as default age)
    print("give_great is executed")
    return f"Hi {name}, you are {age} years old!"


# CALL
# Keyword argument --> asosiy sababi bizning code'ni boshqa dasturchi yanada aniqrog' tushunishi uchun ishlatida. O'zi shundoq ham argument qilib bersak ishlayveradi code, prosta aniqrog' tushunish uchun ishlatiladi
result3 = give_great(name="Steve", age=31)
print("result3:", result3)

# Bu yerda age'ni default argument'dan oladi (yani age=28)
result4 = give_great("John")
print("result4:", result4)

print("===== Scope =====")
b = 100  # 3 - uchinchi priority

# DEFINE


def calculate(a, b):  # 2 - ikkinchi  priority
    c = a * b  # 1 - birinchi priority
    print(f"the c value: {c}")


# CALL
calculate(5, 50)
