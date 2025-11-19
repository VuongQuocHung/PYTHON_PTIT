# std = {"id": 1, "Name": "Vuong Quoc Hung", "address": "Ha Noi"}
# print(std.keys())
# print(std.values())

# class School:
#     def __init__(self, Name, Address):
#         self.name = Name
#         self.address = Address
    
#     def __init__(self, Name):
#         self.name = Name

#     def __init__(self, Name, Address, Phone):
#         self.name = Name
#         self.address = Address
#         self.phone = Phone

#     def getInfo(self):
#         print(self.name, self.address, self.phone)

#     def getInfoSchool(self):
#         print(self.name)


# scl = School("HDA", "Kim Chung")
# scl.getInfoSchool()
from encodings import utf_8

# with open("input.txt", "w", encoding="utf-8") as f:
#     f.write("Xin chào tôi tên là Hưng\n")
#     f.write("\n")
#     f.write("Rất vui được gặp bạn")

fin = open("input.txt", "r", encoding="utf-8")
#print(r.read())

r = open("output.txt", "w", encoding="utf-8")
for line in fin:
    print(line)
    if line.strip() != "":
        r.write(line)

