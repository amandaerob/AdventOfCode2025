start = 50

data = []
with open("day1/input.txt") as file:
    for line in file:
        direction = line[0]
        value = int(line[1:])

        data.append((direction, value))

positions = []
for direction, value in data:
    if direction == "R":
        start = (start + value) % 100
    if direction == "L":
        start = (start - value) % 100
    positions.append((start))

zeros = 0
for position in positions:
    if position == 0:
        zeros = zeros + 1

print(zeros)