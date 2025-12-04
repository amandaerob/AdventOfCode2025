start = 50

data = []
with open("day1/input.txt") as file:
    for line in file:
        direction = line[0]
        value = int(line[1:])

        data.append((direction, value))

zeros = 0 
for direction, value in data:
    if direction == "R":
        zeros += (start + value) // 100
        start = (start + value) % 100
    if direction == "L":
        if start != 0:
            zeros += ((100-start) + value) // 100
        else:
            zeros += value // 100
        start = (start - value) % 100

print(zeros)