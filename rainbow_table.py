from pprint import pprint

from lib import hash_password

FAMOUS_PASSWORDS = {
    "123",
    "1234",
    "12345",
    "foo123",
    "boo123",
    "qwerty",
    "qwerty1",
    "qwerty12",
    "qwerty123",
    "qwerty1234",
}

famous_password_to_hash = {pswd: hash_password(pswd) for pswd in FAMOUS_PASSWORDS}
pprint(famous_password_to_hash)

FAMOUS_PASSWORD_TO_HASH = {
    "123": "a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3",
    "1234": "03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4",
    "12345": "5994471abb01112afcc18159f6cc74b4f511b99806da59b3caf5a9c173cacfc5",
    "boo123": "ac49bb69d1afc392e794962fd1839c0e93e576231ab084957fbefb7c2f96c9bf",
    "foo123": "02b353bf5358995bc7d193ed1ce9c2eaec2b694b21d2f96232c9d6a0832121d1",
    "qwerty": "65e84be33532fb784c48129675f9eff3a682b27168c0ea744b2cf58ee02337c5",
    "qwerty1": "b6ad34b0b6b7e38f878a513b3f7927ebeb4cffb01aeb6d9fd9f9ad67fbc76517",
    "qwerty12": "9c6d405bba2db24bfbd22fc7ff74b39bd9c5e9c6ce66299c6519be517e6ed7c6",
    "qwerty123": "daaad6e5604e8e17bd9f108d91e26afe6281dac8fda0091040a7a6d7bd9b43b5",
    "qwerty1234": "17f80754644d33ac685b0842a402229adbb43fc9312f7bdf36ba24237a1f1ffb",
}
