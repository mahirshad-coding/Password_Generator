import string
import random
char = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
length = int(input("Enter password length: "))
password = ""
for i in range(length):
    
    password += random.choice(char)
print(password)