"""Module quản lý và sắp xếp lộ trình giao hàng của tài xế Ahamove."""


def make_route():
    """Tạo danh sách 5 điểm dừng mẫu theo thứ tự giao hàng."""
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền",
    ]


def check_name(name):
    """Kiểm tra tên điểm dừng có hợp lệ (chuỗi khác rỗng sau khi cắt khoảng trắng) hay không."""
    if not isinstance(name, str):
        return False
    return len(name.strip()) > 0


def insert_stop(route, pos, name):
    """
    Chèn điểm dừng name vào vị trí pos (1-indexed, từ 1 đến len(route) + 1) tại chỗ.
    Tự dịch các phần tử từ cuối về để tránh ghi đè; không dùng insert hoặc cắt lát.
    Trả về (số_điểm_đã_dịch).
    """
    cleaned_name = name.strip()
    target_idx = pos - 1
    current_len = len(route)

    # Thêm một vị trí trống ở cuối để dịch phần tử từ phải sang trái
    route.append(None)

    shifted = 0
    idx = current_len
    while idx > target_idx:
        route[idx] = route[idx - 1]
        shifted += 1
        idx -= 1

    route[target_idx] = cleaned_name
    return shifted


def remove_stop(route, pos):
    """
    Xóa điểm dừng tại vị trí pos (1-indexed, từ 1 đến len(route)) tại chỗ.
    Tự dịch các phần tử phía sau lên trước; không dùng pop(i) hoặc cắt lát.
    Trả về (tên_điểm_đã_xóa, số_điểm_đã_dịch).
    """
    target_idx = pos - 1
    removed_name = route[target_idx]
    last_idx = len(route) - 1

    shifted = 0
    idx = target_idx
    while idx < last_idx:
        route[idx] = route[idx + 1]
        shifted += 1
        idx += 1

    # Bỏ phần tử dư ở cuối danh sách (pop() không chỉ số)
    route.pop()
    return removed_name, shifted


def reverse_range(route, start_idx, end_idx):
    """
    Đảo ngược các phần tử trong đoạn [start_idx, end_idx] (inclusive) tại chỗ bằng hai chỉ số.
    Không dùng reverse(), [::-1], reversed(), hoặc cắt lát.
    Trả về số lần đổi chỗ.
    """
    left = start_idx
    right = end_idx
    swaps = 0

    while left < right:
        temp = route[left]
        route[left] = route[right]
        route[right] = temp
        swaps += 1
        left += 1
        right -= 1

    return swaps


def reverse_route(route):
    """Đảo ngược toàn bộ lộ trình tại chỗ và trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """
    Xoay lộ trình để bắt đầu từ điểm thứ k (1-indexed, từ 1 đến len(route)) tại chỗ.
    Thực hiện bằng 3 lần đảo đoạn (đoạn đầu, đoạn sau, cả lộ trình); trả về số lần đổi chỗ.
    """
    n = len(route)
    if n <= 1 or k <= 1 or k > n:
        return 0

    cut = k - 1
    swaps = 0
    # 1. Đảo đoạn đầu [0 .. cut - 1]
    swaps += reverse_range(route, 0, cut - 1)
    # 2. Đảo đoạn sau [cut .. n - 1]
    swaps += reverse_range(route, cut, n - 1)
    # 3. Đảo toàn bộ lộ trình [0 .. n - 1]
    swaps += reverse_range(route, 0, n - 1)
    return swaps