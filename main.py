import random

alfabet = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

n = int(input("Введите длину пароля: "))
password = ""

for i in range(n):
    password += random.choice(alfabet)

print("твой сгенерированный пароль:", password)
