"""Chương trình menu dòng lệnh bảng doanh số TGDĐ."""

from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking,
                      best_and_worst, count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, employee in enumerate(rows, 1):
        print(f"{index}. {format_staff(employee)}")


def view_menu(staff):
    """Chức năng 1: xem theo thứ tự bảng hoặc theo xếp hạng."""
    if not staff:
        print(EMPTY)
        return
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print_rows(staff)
    elif choice == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2: cộng doanh số đơn mới hoặc xóa nhân viên."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn cách cập nhật: ").strip()
    if choice == "1":
        code = input("Mã nhân viên: ")
        amount = input("Doanh số đơn mới (triệu): ")
        try:
            employee = add_sales(staff, code, amount)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đã cập nhật: {format_staff(employee)}")
    elif choice == "2":
        code = input("Mã nhân viên: ")
        try:
            employee = remove_staff(staff, code)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đã xóa {employee[0]} - {employee[1]}. Còn {len(staff)} nhân viên.")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4: đếm KPI hoặc xem doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()
    if choice == "1":
        threshold = input("Ngưỡng KPI (triệu): ")
        try:
            count = count_kpi(staff, threshold)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đạt KPI {threshold.strip()} triệu: {count}/{len(staff)} nhân viên.")
    elif choice == "2":
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f}".replace(".", ",") + " triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính cho đến khi chọn thoát."""
    staff = make_staff()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            best, worst = best_and_worst(staff)
            if best is None:
                print(EMPTY)
            else:
                print(f"Cao nhất: {format_staff(best)}")
                print(f"Thấp nhất: {format_staff(worst)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
