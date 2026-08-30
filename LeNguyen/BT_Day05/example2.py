

try: 
    a = int(input("Input number a: "))
    b = int(input("Input number b: "))
    print(a/b)

# except TypeError:
#     print(TypeError)

# except ValueError:
#     print(ValueError)

# except ZeroDivisionError:
#     print(f"Result: {a/b}", ZeroDivisionError)

# except (ValueError, ZeroDivisionError, TypeError) as e:
#     print("Error: ", e)

except Exception as e:
    print("Error: ", e)

else:
    print("Result: ", a/b)