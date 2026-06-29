from lib import hash_password

print(hash_password("123"))
print(hash_password("123" * 1000))
print(hash_password("123" * 999 + "124"))
