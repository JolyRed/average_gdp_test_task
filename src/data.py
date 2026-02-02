import csv


def average_gdp_by_country(filepaths):
    sums = {}
    counts = {}

    for path in filepaths:
        with open(path, newline='') as fh:
            reader = csv.DictReader(fh)
            for row in reader:
                country = row.get('country')
                if not country:
                    # если нет названия страны — пропускаем строку
                    continue
                g = row.get('gdp')
                if not g:
                    # если нет значения gdp — пропускаем
                    continue
                try:
                    val = float(g)
                except Exception:
                    # если gdp не число — пропускаем строку
                    continue

                if country in sums:
                    sums[country] += val
                    counts[country] += 1
                else:
                    sums[country] = val
                    counts[country] = 1

    result = []
    for c in sums:
        avg = sums[c] / counts[c]
        result.append((c, avg))

    # сортируем по среднему значению по убыванию
    result.sort(key=lambda x: x[1], reverse=True)
    return result

