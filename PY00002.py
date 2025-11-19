import os
import csv

def main():
    branch_total = {}
    day_total = {}

    total_files = 0
    bad_files = 0

    folder = "./"

    for filename in os.listdir(folder):
        if not filename.endswith(".csv"):
            continue

        total_files += 1
        path = os.path.join(folder, filename)

        parts = filename[:-4].split("_", 1)
        if len(parts) != 2:
            bad_files += 1
            continue

        branch, day = parts

        try:
            with open(path, encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    bad_files += 1
                    continue
                f.seek(0)

                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        qty = int(row["Số lượng"])
                        price = int(row["Đơn giá"])
                        revenue = qty * price
                        branch_total[branch] = branch_total.get(branch, 0) + revenue
                        day_total[day] = day_total.get(day, 0) + revenue
                    except:
                        continue
        except:
            bad_files += 1
            continue

    print(f"{total_files - bad_files} {bad_files}")

    total = 0
    for branch in sorted(branch_total):
        print(f"{branch} {branch_total[branch]}")
        total += branch_total[branch]
    print(f"total {total}")

    if day_total:
        best_day, best_rev = max(day_total.items(), key=lambda x: x[1])
        print(f"{best_day} {best_rev}")

if __name__ == "__main__":
    main()
