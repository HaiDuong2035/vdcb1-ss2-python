print(" --- EMERGENCY TRIAGE SYSTEM -- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")

# Nhập heart_rate = 135 => YELLOW
# trong if - else, chương trình sẽ chạy lần lượt từ if => elif => else, nếu có 1 điều kiện đúng, lập tức bỏ qua các câu lệnh đằng sau
# Khối RED bị bỏ qua vì mệnh đề if đã trả về true nên bỏ qua tất cả mệnh đề sau đó

#Sửa code
print(" --- EMERGENCY TRIAGE SYSTEM -- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120: # Kiểm tra > 120
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100: # Nếu mệnh đề trên sai => heart_rate < 120 nên kiểm tra > 100
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60: # Nếu mệnh đề trên sai => heart_rate < 100 nên kiểm tra < 60
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else: # Trường hợp còn lại là heart_rate nằm trong khoảng 60 - 100
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")