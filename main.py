"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not route:
                print("Lộ trình trống.")
            else:
                print(" -> ".join(f"{idx}. {stop}" for idx, stop in enumerate(route, start=1)))

        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifts} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            print("1. Đảo ngược lộ trình")
            print("2. Bắt đầu từ điểm thứ k")
            sub_choice = input("Chọn cách sắp lại (1-2): ").strip()
            if sub_choice == "1":
                swaps = reverse_route(route)
                print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
            elif sub_choice == "2":
                try:
                    k = read_pos("Bắt đầu từ điểm thứ: ")
                    swaps = rotate_route(route, k)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
