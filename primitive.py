print("====== number ======")
# in JAVA & C++, variable is a name of storage location!
# in Python, varibale is named referance!

count = 100
count_type = type(count)
print(f"the count: {count}, and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)

print("====== string ======")
# MEHTODS: upper() lower() title() find() replace()

course = "AI Python FullStack"
result = type(course)
print(f'the result with type method: {result}')

result = course.title()
print(f'the result with title method:', {result})

result = course.upper()
print(f'the result with upper method:', {result})

result = course.replace("FullStack", "MasterClass")
print(f'the result with replace method:', {result})
print(result)

print("====== boolean ======")
# functions --> type() input() bool() int() str()

# y = input("Give your value for y: ")
# print("y:", y)

# result3 = y.isnumeric()
# print(f"the input value is numeric: {result3}")

# TRUTHY vs FALSY value
# TRUTHY --> True, 100, -100, "MIT"
# FALSY --> False, 0, "", None

test_falsy = "" or False or None or 0
test_truthy = "MIT" or True or 77 or -77
print("The FALSY:", bool(test_falsy))
print("The TRUTHY:", bool(test_truthy))
