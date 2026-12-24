import random
import string


def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))

def generate_user_data():

    email = generate_random_string(10)+"@example.com"
    password = generate_random_string(10)
    name = generate_random_string(10)
    return {
        "email": email,
        "password": password,
        "name": name
    }