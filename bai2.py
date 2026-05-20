total_revenue = 0
aim_revenue = 0
for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    total_revenue += revenue
    average_revenue = revenue / 7
    if revenue >= 5000000:
        aim_revenue += 1

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu tuần: {total_revenue}")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue}")
print(f"Số ngày đạt doanh thu mục tiêu ( >= 5,000,000 ): {aim_revenue}")
