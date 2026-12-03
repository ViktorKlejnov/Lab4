p = 61
q = 53
n = p * q
phi = (p - 1) * (q - 1)

e = 17
d = pow(e, -1, phi)

message = 'Hi'
m = int.from_bytes(message.encode("utf-8"), byteorder="big")

assert m < n, "Сообщение слишком длинное для данного ключа!"

ciphertext = pow(m, e, n)
print(f"Зашифрованное число {ciphertext}")

decrypted_m = pow(ciphertext, d, n)

decrypted_bytes = decrypted_m.to_bytes(
    (decrypted_m.bit_length() + 7) // 8, byteorder="big"
)
print(f"Расшифрованный текст: {decrypted_bytes.decode('utf-8')}")