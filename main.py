import hashlib
import os


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def hash_password_with_salt(password: str, salt: bytes) -> str:
    return hashlib.sha256(salt + password.encode()).hexdigest()


def create_user(username: str, password: str) -> dict:
    salt = os.urandom(16)
    password_hash = hash_password_with_salt(password, salt)

    return {"username": username, "salt": salt.hex(), "password_hash": password_hash}


def check_password(input_password: str, saved_salt: str, saved_hash: str) -> bool:
    salt = bytes.fromhex(saved_salt)
    input_hash = hash_password_with_salt(input_password, salt)

    return input_hash == saved_hash


print("=== 1. Плохой вариант: пароль в открытом виде ===")

users_plain = {"alice": "qwerty123", "bob": "qwerty123"}

print(users_plain)


print("\n=== 2. Просто хеш ===")

print(hash_password("qwerty123"))
print(hash_password("qwerty124"))


print("\n=== 3. Одинаковые пароли дают одинаковые хеши ===")

alice_hash = hash_password("qwerty123")
bob_hash = hash_password("qwerty123")

print("alice:", alice_hash)
print("bob:  ", bob_hash)


print("\n=== 4. Радужная таблица ===")

popular_passwords = ["123456", "password", "qwerty", "qwerty123", "admin"]

rainbow_table = {}

for password in popular_passwords:
    password_hash = hash_password(password)
    rainbow_table[password_hash] = password

stolen_hash = hash_password("qwerty123")

print("Украденный хеш:", stolen_hash)
print("Найденный пароль:", rainbow_table.get(stolen_hash))


print("\n=== 5. Соль ===")

alice = create_user("alice", "qwerty123")
bob = create_user("bob", "qwerty123")

print("alice:", alice)
print("bob:  ", bob)


print("\n=== 6. Проверка пароля ===")

print(
    "Правильный пароль:",
    check_password("qwerty123", alice["salt"], alice["password_hash"]),
)
print(
    "Неверный пароль:  ",
    check_password("wrong-password", alice["salt"], alice["password_hash"]),
)
