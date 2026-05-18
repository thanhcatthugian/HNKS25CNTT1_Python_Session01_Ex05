patient_name = str(input("Họ tên: "))

patient_id = str(input("Mã bệnh nhân: "))

patient_temperature = float(input("Nhiệt độ bệnh nhân: "))

heart_rate = int(input("Nhịp tim: "))

weight = float(input("Cân nặng: "))

print("--- Phiếu Khám Bệnh Điện Tử ---\n"
      f"Tên bệnh nhân: {patient_name}\n"
      f"Mã bệnh nhân: {patient_id}\n"
      f"Nhiệt độ bệnh nhân: {patient_temperature} độ C\n"
      f"Nhịp tim: {heart_rate} nhịp/phút\n"
      f"Cân nặng: {weight} kg\n"
      )

print("--- Log hệ thống ---\n"
      f"Tên bệnh nhân: {patient_name}\n"
      f"Kiểu dữ liệu: {type(patient_name)}\n"
      f"Mã bệnh nhân: {patient_id}\n"
      f"Kiểu dữ liệu: {type(patient_id)}\n"
      f"Nhiệt độ bệnh nhân: {patient_temperature} độ C\n"
      f"Kiểu dữ liệu: {type(patient_temperature)}\n"
      f"Nhịp tim: {heart_rate} nhịp/phút\n"
      f"Kiểu dữ liệu: {type(heart_rate)}\n"
      f"Cân nặng: {weight} kg\n"
      f"Kiểu dữ liệu: {type(weight)}\n"
      )