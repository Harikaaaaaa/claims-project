def denial_rate(denied, total):
    return round(denied / total * 100)

print(denial_rate(10, 1000))
print(denial_rate(5, 10))
print(denial_rate(2, 3))