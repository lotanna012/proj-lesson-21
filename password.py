import random
import string
def generate_password(length=12):
    characters=string.ascii_lowercase=string.ascii_uppercase
    password= ''.join(random.choice(characters) for_ in range (length))
    return password
print("generated password:",generate_password(12))