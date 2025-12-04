with open("day2/input.txt") as file:
    line = file.readline()
    ranges = line.split(",")

codes = []
for r in ranges:
    bounds = r.split("-")
    lower = int(bounds[0])
    upper = int(bounds[1])
    codes.extend(range(lower, upper + 1))

invalid_codes = []
for c in codes:
    digits = [int(a) for a in str(c)]
    if len(digits) % 2 == 0:
        mid = len(digits) // 2
        first_half = digits[:mid]
        second_half = digits[mid:]
        if first_half == second_half:
            invalid_codes.append(c)
        
print(sum(invalid_codes))