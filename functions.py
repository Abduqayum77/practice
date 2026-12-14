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
