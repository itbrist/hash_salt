# Password Hashing and Salting

An educational project demonstrating three approaches to storing user passwords — from insecure to correct.

## Concept

When a user registers, they enter a password. How should it be stored in the database?

### Case 1 — plain text (`case1_as_is.py`)

The password is stored as-is. If the database is leaked, an attacker immediately gets all passwords.

```
db was stolen:
[{'name': 'oleg', 'password': 'qwerty123'},
 {'name': 'kolya', 'password': '1s%kw@pqs'},
 {'name': 'anna', 'password': 'qwerty123'}]
```

### Case 2 — hash without salt (`case2_w_hash.py`)

The password is run through SHA-256 before being saved. Hashing is a one-way operation — the original password cannot be recovered from it directly.

```
db was stolen:
[{'name': 'oleg',  'password_hash': 'daaad6e5...'},
 {'name': 'kolya', 'password_hash': 'b3a8f94c...'},
 {'name': 'anna',  'password_hash': 'daaad6e5...'}]
```

The problem: identical passwords (`qwerty123` for both oleg and anna) produce identical hashes. A rainbow table attack (`rainbow_table.py`) can recover popular passwords from pre-computed hashes.

### Case 3 — hash with salt (`case3_w_salt_hash.py`)

A random salt (16 bytes) is added to the password before hashing. Identical passwords now produce different hashes, rendering rainbow tables useless.

```
db was stolen:
[{'name': 'oleg',  'password_hash': 'a1f3bc...', 'salt': '3e4a1f...'},
 {'name': 'kolya', 'password_hash': '9d72ee...', 'salt': 'f8c201...'},
 {'name': 'anna',  'password_hash': '4b89ac...', 'salt': '12de87...'}]
```

The salt is stored alongside the hash — it is not a secret. Its purpose is not to hide data, but to make each hash unique.

## Files

| File | What it does |
|------|-------------|
| `case1_as_is.py` | Storing passwords in plain text |
| `case2_w_hash.py` | Storing SHA-256 hashes |
| `case3_w_salt_hash.py` | Storing salted hashes |
| `rainbow_table.py` | Example of a rainbow table attack on unsalted hashes |
| `hash_example.py` | Hash function properties: determinism and the avalanche effect |
| `lib.py` | `hash_password` and `hash_password_with_salt` functions |
| `user_input.py` | Test user data |

## Running

```bash
uv run case1_as_is.py
uv run case2_w_hash.py
uv run case3_w_salt_hash.py
uv run rainbow_table.py
```

## Summary

| Approach | DB leak | Rainbow tables | Identical passwords visible |
|----------|---------|---------------|----------------------------|
| Plain text | All passwords exposed | — | Yes |
| Hash without salt | Hashes, but crackable | Vulnerable | Yes |
| Hash with salt | Hashes, resistant to attacks | Resistant | No |

> In production, replace SHA-256 with purpose-built algorithms: **bcrypt**, **scrypt**, or **Argon2** — they are intentionally slow, making brute-force attacks computationally expensive.
