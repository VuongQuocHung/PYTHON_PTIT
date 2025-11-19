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

# Trong thư mục hiện tại có nhiều file .csv, mỗi file tương ứng với dữ liệu bán hàng của một chi nhánh trong một ngày. Tên file có định dạng:
# <chi_nhánh>_<ngày>.csv
# Ví dụ:
# hanoi_2025-11-01.csv
# hcm_2025-11-02.csv
# hue_2025-11-03.csv
# Mỗi file chứa dữ liệu theo định dạng sau:
# Ngày,Mã sản phẩm,Số lượng,Đơn giá
# 2025-11-01,SP001,3,150000
# 2025-11-01,SP002,2,200000
# ...
# Một số file có thể:
# Trống.
# Có giá trị "invalid" hoặc thiếu dữ liệu.
# Không phải file .csv
# Chương trình cần đọc tất cả các file .csv hợp lệ trong thư mục hiện tại và in ra màn hình các thống kê sau:
# Tổng số file đọc được và số file lỗi (file lỗi được định nghĩa là file .csv trống).
# Tổng doanh thu của từng chi nhánh (các chi nhánh xếp theo thứ tự alphabet khi in ra).
# Tổng doanh thu toàn công ty.
# Ngày có doanh thu cao nhất toàn hệ thống.
# Định dạng đầu ra
# Kết quả in ra theo đúng định dạng:
# <số_file_đọc_thành_công> <số_file_lỗi>
# <chi_nhánh_1> <doanh_thu>
# <chi_nhánh_2> <doanh_thu>
# ...
# total <tổng_doanh_thu_toàn_công_ty>
# <ngày> <doanh_thu_cao_nhất>