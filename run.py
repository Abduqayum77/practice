# Dunder:
#  __builtins__ --> python'ning system varibale hisoblanadi,
#  __init__ --> python'ning nigizi,
#  __name__, __main__, __file__, __doc__, __package__
message = "PYTHON: Everything is an object"
print(message)

result = type(message)
print("Type of message:", result)

''' In Python, there are builtin tools:
 (1) TYPES --> int, float, str, list, dict
 (2) FUNCTIONS --> print(), len(), type(), input()
 (3) CONSTANTS --> True, False, None
'''

print(dir(__builtins__))  # List all built-in functions and constants

# Using AI with TODO command
# import math
# # TODO: Add more mathematical operations
# print("Mathematical operations:")
# print("Square root of 16:", math.sqrt(16))
# print("Power of 2 to the 3rd:", math.pow(2, 3))
# print("Ceiling of 4.2:", math.ceil(4.2))
# print("Floor of 4.8:", math.floor(4.8))
