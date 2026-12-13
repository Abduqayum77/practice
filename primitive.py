print("====== number ======")
# in JAVA & C++, variable is a name of storage location!
# in Python, varibale is named referance!

count = 100
count_type = type(count)
print(f"the count: {count}, and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
