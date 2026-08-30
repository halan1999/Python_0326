# Only store unique value, return random position

numbers = {1,2,3,4,5,6,3,2,1}

print(numbers)

emails = {"abc@gmail.com", "bca@gmail.com", "c@gmail.com", "abc@gmail.com"}

emails.add("d@gmail.com")

# delete

# generate error if element does not exits
emails.remove("d@gmail.com")

# do not generate error if element does not exits
emails.discard("d@gmail.com")



#####
# create list
newEmails = ["a@gmail.com", "b@gmail.com", "b@gmail.com", "c@gmail.com"]

# print set of newEmails
print(set(newEmails))