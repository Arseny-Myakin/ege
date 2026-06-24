from string import digits, ascii_uppercase
data = "XX02345A1XX"
alph = digits + ascii_uppercase
good = alph[:12]
bad = alph[12:]
breaks = [0]
for i in range(len(data)):
    if data[i] in bad:
        breaks.append(i)
breaks.append(len(data))
for i in range(1, len(breaks)):
    part = data[breaks[i-1] + 1:breaks[i]]
