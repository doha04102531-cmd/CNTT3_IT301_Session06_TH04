"""Chương trình CLI quản lý lộ trình giao hàng Ahamove."""

from lo_trinh import (
    check_name,
    insert_stop,
    make_route,
    remove_stop,
    reverse_route,
    rotate_route,
)


def parse_int_in_range(raw_value, min_val, max_val):
    """Kiểm tra chuỗi có biểu diễn số nguyên trong [min_val, max_val] hay không."""
    text = raw_value.strip()
    if not text:
        return None
    if text.startswith("-"):
        return None
    if not text.isdigit():
        return None
    val = int(text)
    if min_val <= val <= max_val:
        return val
    return None


def print_main_menu():
    """In tiêu đề và menu chính của Ahamove."""
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def format_route(route):
    """Định dạng lộ trình theo dạng '1. Điểm A -> 2. Điểm B -> ...'."""
    parts = []
    for idx, stop in enumerate(route, start=1):
        parts.append(f"{idx}. {stop}")
    return " -> ".join(parts)


def run():
    """Chạy vòng lặp menu chính của ứng dụng."""
    route = make_route()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            if not route:
                print("Lộ trình đang trống.")
            else:
                print(format_route(route))
        elif choice == "2":
            raw_pos = input("Vị trí chèn: ")
            name = input("Tên điểm dừng: ")
            max_pos = len(route) + 1
            pos = parse_int_in_range(raw_pos, 1, max_pos)
            if pos is None:
                print(f"Lỗi: Vị trí phải từ 1 đến {max_pos}")
            elif not check_name(name):
                print("Lỗi: Tên điểm dừng không được để trống.")
            else:
                shifted = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifted} điểm).")
        elif choice == "3":
            if not route:
                print("Lỗi: Lộ trình đang trống, không thể xóa.")
            else:
                raw_pos = input("Vị trí xóa: ")
                max_pos = len(route)
                pos = parse_int_in_range(raw_pos, 1, max_pos)
                if pos is None:
                    print(f"Lỗi: Vị trí phải từ 1 đến {max_pos}")
                else:
                    removed_name, shifted = remove_stop(route, pos)
                    print(f"Đã xóa {removed_name} (dịch {shifted} điểm).")
        elif choice == "4":
            print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
            sub_choice = input("Chọn thao tác: ").strip()
            if sub_choice == "1":
                swaps = reverse_route(route)
                print(f"Đã đảo ngược lộ trình (đổi chỗ {swaps} lần).")
            elif sub_choice == "2":
                if not route:
                    print("Lỗi: Lộ trình đang trống.")
                else:
                    raw_k = input("Bắt đầu từ điểm thứ k: ")
                    max_k = len(route)
                    k = parse_int_in_range(raw_k, 1, max_k)
                    if k is None:
                        print(f"Lỗi: Điểm bắt đầu phải từ 1 đến {max_k}")
                    else:
                        swaps = rotate_route(route, k)
                        print(f"Đã xoay lộ trình bắt đầu từ điểm {k} (đổi chỗ {swaps} lần).")
            else:
                print("Lựa chọn sắp xếp không hợp lệ.")
        elif choice == "5":
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()