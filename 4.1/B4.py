info = {
    "ten": input("Tên: "),
    "tuoi": input("Tuổi: "),
    "email": input("Email: "),
    "skype": input("Skype: "),
    "dia_chi": input("Địa chỉ: "),
    "noi_lam_viec": input("Nơi làm việc: ")
}

with open("setInfo.txt", "w", encoding="utf-8") as f:
    for key, value in info.items():
        f.write(f"{key}: {value}\n")