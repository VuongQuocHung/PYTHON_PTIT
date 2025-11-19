import csv
 
class ThiSinh:
    def __init__(self, id, name, score, ethnicity, region):
        self.id = "TS{:02d}".format(id)
        self.name = ' '.join(name.strip().split()).title()
        self.raw_score = float(score)
        self.ethnicity = ethnicity
        self.region = int(region)

        self.total_score = self.calc()

        if self.total_score >= 25.5: self.status = "Do"
        else: self.status = "Truot"

    def calc(self):
        bonus = 0
        if self.region == 1: bonus += 1.5
        elif self.region == 2: bonus += 1.0

        if self.ethnicity != 'Kinh': bonus += 1.5

        return self.raw_score + bonus

    def __str__(self):
        return f"{self.id} {self.name} {self.total_score:.1f} {self.status}" 
    

def solve():
    dsts = []
    
    try:
        with open('thisinh.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            for i, row in enumerate(reader, 1):
                ts = ThiSinh(i, row['name'], row['score'], row['ethnicity'], row['region'])
                dsts.append(ts)
    except FileNotFoundError:
        print("Khong tim thay file thisinh.csv")
        return
    
    dsts.sort(key=lambda x: (-x.total_score, x.id))

    for ts in dsts:
        print(ts)
    
if __name__ == "__main__":
    solve()