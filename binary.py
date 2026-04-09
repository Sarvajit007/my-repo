def add_binary(a, b):
    result = bin(int(a, 2) + int(b, 2))
    return result[2:]
print(add_binary("101", "110"))