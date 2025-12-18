from math import gcd
p = 71
q = 101

print(f"n={p*q}")
phi = (p-1)*(q-1)
print(f"phi={phi}")
pe = []
for i in range(2, phi):
    if gcd(i, phi) == 1:
        pe.append(i)
        if len(pe) == 12:
            break

print(f"e={pe[-1]}")
d = 0
for i in range(0, phi):
    if (i*pe[-1]) % phi == 1:
        d = i
        break

print(f"d={d}")
# кодирумое слово:
example_string = "код"
print(f"шифруемое слово={example_string}")
example_string_numeric = [ord(c) for c in example_string]
print(f"закодированная строка={example_string_numeric}")

encrypted = []
for c in example_string_numeric:
    encrypted.append(c ** pe[-1] % (p*q))

print(f"зашифровка={encrypted}")
print(f"шифр={' '.join([str(i) for i in encrypted])}")

decrypted = []
for c in encrypted:
    decrypted.append(c ** d % (p*q))

print(f"расшифровка={decrypted}")
print(f"результат={''.join([chr(i) for i in decrypted])}")
