filename = "output.txt"

text = input("Nhập đoạn văn: ")

# Ghi vào file
with open(filename, 'w', encoding='utf-8') as f:
    f.write(text)

# Đọc lại và hiển thị
with open(filename, 'r', encoding='utf-8') as f:
    print("\nNội dung file:")
    print(f.read())