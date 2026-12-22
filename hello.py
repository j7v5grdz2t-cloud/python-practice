import csv

totals = {}
count = {}
average = {}

with open("sales.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        if row[0] not in totals:
            totals[row[0]] = 0
            count[row[0]] = 0

        totals[row[0]] += int(row[1])
        count[row[0]] += 1



for name in totals:
    print(
        name,
        "合計", totals[name], "円",
        "販売", count[name], "回",
        "平均", average[name]
    )