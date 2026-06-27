from cal import Cal

# Static method 
a = Cal.add(3,4)
print(a)

# Need to create a object to call a method if this method is not a static method 
calc = Cal()
calc.intro()