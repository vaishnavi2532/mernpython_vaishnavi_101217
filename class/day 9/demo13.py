s1 = {11,22,33,44,55,66}

print(s1)

for value in s1:
    print(value)

s1.add(55)
s1.pop()

s1.remove(44)

print(s1)

s2 = {10,20,30,40,50,60}

s3 = {70,80,90,60,50,40}

print(f"union = {s2.union(s3)}")

print(f"intersection = {s2.intersection(s3)}")
