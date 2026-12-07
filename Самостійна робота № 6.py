text = "hello"
shift = 3

encrypted = ""
for char in text:
    offset = (ord(char) - ord("a") + shift) % 26
    encrypted += chr(ord("a") + offset)

print(f'Зашифрований текст: "{encrypted}"')
