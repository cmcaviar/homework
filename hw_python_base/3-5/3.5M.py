from sys import stdin
import json

file_name = input() # называй файл "data.json"
with open(file_name, encoding="UTF-8") as file_in:
    records = json.load(file_in)
for line in stdin.readlines():
    index = line.find("==")
    records[line[:index - 1]] = line[index + 3:].strip()

with open(file_name, "w", encoding="UTF-8") as file_out:
    json.dump(records, file_out, ensure_ascii=False, indent=4)

