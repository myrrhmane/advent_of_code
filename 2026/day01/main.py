data = open("day01/input.txt").read().split("\n")
data = [int(id_code) for id_code in data]

id_counts = {}

for id_code in data:
    id_counts[id_code] = id_counts.get(id_code, 0) + 1

id_codes = id_counts.keys()

id_codes_by_frequency = sorted(id_counts, key=id_counts.get, reverse=True)

print(id_codes_by_frequency[0] * id_codes_by_frequency[1] * id_codes_by_frequency[2])

id_codes_by_frequency = sorted(id_counts, key=id_counts.get, reverse=False)

print(id_codes_by_frequency[0] * id_codes_by_frequency[1] * id_codes_by_frequency[2])