import csv

class ThiSinh:
    def __init__(self, id_num, name, score, ethnicity, region):
        self.id = "TS{:02d}".format(id_num)
        
        self.name = ' '.join(name.strip().split()).title()
        
        self.raw_score = float(score)
        self.ethnicity = ethnicity.strip()
        self.region = int(region)
        
        self.total_score = self.calculate_total()
        
        self.status = "Do" if self.total_score >= 25.5 else "Truot"

    def calculate_total(self):
        bonus = 0
        
        if self.region == 1:
            bonus += 1.5
        elif self.region == 2:
            bonus += 1.0

        if self.ethnicity != 'Kinh':
            bonus += 1.5
            
        return self.raw_score + bonus

    def __str__(self):
        return f"{self.id} {self.name} {self.total_score:.1f} {self.status}"

def solve():
    ds_thisinh = []
    
    try:
        with open('thisinh.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for i, row in enumerate(reader, 1):
                ts = ThiSinh(
                    i, 
                    row['name'], 
                    row['score'], 
                    row['ethnicity'], 
                    row['region']
                )
                ds_thisinh.append(ts)
                
    except FileNotFoundError:
        print("Khong tim thay file thisinh.csv")
        return


    ds_thisinh.sort(key=lambda x: (-x.total_score, x.id))

    for ts in ds_thisinh:
        print(ts)

if __name__ == "__main__":
    solve()


# Theo quy định mới, điểm tuyển sinh vào trường PTIT sau khi tính tổng sẽ được cộng thêm điểm ưu tiên, cụ thể:
# Thí sinh khu vực 1: cộng 1.5 điểm
# Thí sinh khu vực 2: cộng 1.0 điểm
# Thí sinh khu vực 3: không cộng điểm
# Thí sinh dân tộc Kinh: không cộng điểm
# Thí sinh các dân tộc khác: cộng 1.5 điểm
# Hãy tính tổng điểm sau khi cộng ưu tiên và xác định tình trạng trúng tuyển.
# Biết rằng điểm chuẩn của PTIT năm nay là 25.5 điểm.
# Input
# Tệp thisinh.csv có header đúng thứ tự:
# name,score,ethnicity,region
# Trong đó:
# name: Họ tên (chưa chuẩn hóa)
# score: Điểm thi (số thực, ≤ 30)
# ethnicity: Dân tộc (ví dụ: Kinh, Dao, …)
# region: Khu vực (1, 2 hoặc 3)
# Mỗi dòng tiếp theo là 1 thí sinh.
# Output
# Ghi ra danh sách thí sinh đã được sắp xếp theo:
# Tổng điểm sau ưu tiên giảm dần
# Nếu tổng điểm bằng nhau thì theo mã thí sinh tăng dần (mã được đặt theo thứ tự nhập từ TS01, TS02, …).
# Thông tin cần in ra cho mỗi thí sinh:
# Mã thí sinh (TSxx)
# Họ tên đã chuẩn hoá (viết hoa chữ cái đầu, các từ cách nhau 1 khoảng trắng)
# Tổng điểm (đúng 1 chữ số thập phân)
# Trạng thái: "Do" nếu tổng điểm ≥ 25.5, ngược lại "Truot"

