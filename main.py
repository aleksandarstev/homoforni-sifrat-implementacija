import random
import string

frequencies = {
    'E': 12, 'T': 9, 'A': 8, 'O': 8, 'I': 7,
    'N': 7, 'S': 6, 'H': 6, 'R': 6, 'D': 4,
    'L': 4, 'C': 3, 'U': 3, 'M': 2, 'W': 2,
    'F': 2, 'G': 2, 'Y': 2, 'P': 2, 'B': 1,
    'V': 1, 'K': 1, 'J': 1, 'X': 1, 'Q': 1,
    'Z': 1
}


def generate_symbols(n):
    base = []

    # add greek letters
    for cp in range(0x0370, 0x0400):
        base.append(chr(cp))

    # add cyrillic letters 
    for cp in range(0x0500, 0x0530):
        base.append(chr(cp))


    for cp in range(0x1E00, 0x1F00): # add latin extended letters
        base.append(chr(cp))

    # if is not enough add extended letters
    if len(base) < n:
        for cp in range(0x1F00, 0x2000):
            base.append(chr(cp))


    base = list(dict.fromkeys(base)) # remove duplicates while preserving order

    if len(base) < n:
        raise ValueError(f"Symbol pool premali: {len(base)} < {n}")

    random.shuffle(base)
    return base[:n]


required = sum(frequencies.values()) * 2
symbols = generate_symbols(required)

map_enc = {}
map_dec = {}

i = 0

for letter, count in frequencies.items():
    map_enc[letter] = []
    map_enc[letter.lower()] = []

    for _ in range(count):
        s1 = symbols[i]
        s2 = symbols[i + 1]
        i += 2

        map_enc[letter].append(s1)
        map_enc[letter.lower()].append(s2)

        map_dec[s1] = letter
        map_dec[s2] = letter.lower()



def encrypt(text):
    out = []

    for ch in text:
        if ch == " ":
            out.append("[SPACE]")
        elif ch in map_enc:
            out.append("[" + random.choice(map_enc[ch]) + "]")
        else:
            out.append("[" + ch + "]")

    return "".join(out)



def decrypt(text):
    tokens = []
    buff = ""
    inside = False

    for c in text:
        if c == "[":
            buff = ""
            inside = True
        elif c == "]":
            tokens.append(buff)
            inside = False
        elif inside:
            buff += c

    result = []

    for t in tokens:
        if t == "SPACE":
            result.append(" ")
        elif t in map_dec:
            result.append(map_dec[t])
        else:
            result.append(t)

    return "".join(result)

def debug_codes(enc): 
    for ch in enc:
        if ch not in "[]":
            print(ch, "->", ord(ch))



if __name__ == "__main__":
    while True:
        message = input("Enter text: ")

        enc = encrypt(message)
        print("\nEncrypted:")
        print(enc)

        dec = decrypt(enc)
        print("\nDecrypted:")
        print(dec)

        if input("\nExit? (x): ").lower() == "x":
            break