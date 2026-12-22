"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""



def _selection_sort(items):
    """Sắp xếp chọn tại chỗ trên danh sách bản sao.

    Ý tưởng: Ở mỗi vị trí i, tìm phần tử nhỏ nhất trong đoạn [i..n-1] rồi đổi chỗ về vị trí i.
    Độ phức tạp: Thời gian O(n^2) trong mọi trường hợp; bộ nhớ phụ O(1).
    """
    n = len(items)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if items[j] < items[min_idx]:
                min_idx = j
        if min_idx != i:
            items[i], items[min_idx] = items[min_idx], items[i]


def _insertion_sort(items):
    """Sắp xếp chèn tại chỗ trên danh sách bản sao.

    Ý tưởng: Giữ đoạn đầu [0..i-1] luôn đã sắp xếp; lấy items[i] dịch các phần tử lớn hơn sang phải rồi chèn vào đúng chỗ.
    Độ phức tạp: Thời gian tốt nhất O(n) khi gần xếp sẵn, xấu nhất O(n^2); bộ nhớ phụ O(1).
    """
    for i in range(1, len(items)):
        current_item = items[i]
        j = i - 1
        while j >= 0 and items[j] > current_item:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current_item


def same_items_v1(cart_a, cart_b):
    """Giải pháp 1 (Selection sort trên bản sao): True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: Sao chép hai giỏ, sắp xếp bằng Selection sort rồi so sánh từng cặp phần tử cùng chỉ số.
    Độ phức tạp: Thời gian O(n^2) ở mọi trường hợp (n là số món); bộ nhớ phụ O(n) cho hai bản sao.
    """
    if len(cart_a) != len(cart_b):
        return False
    copy_a = cart_a[:]
    copy_b = cart_b[:]
    _selection_sort(copy_a)
    _selection_sort(copy_b)
    for idx in range(len(copy_a)):
        if copy_a[idx] != copy_b[idx]:
            return False
    return True


def same_items_v2(cart_a, cart_b):
    """Giải pháp 2 (Insertion sort trên bản sao): True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ.

    Ý tưởng: Sao chép hai giỏ, sắp xếp bằng Insertion sort rồi so sánh từng cặp phần tử cùng chỉ số.
    Độ phức tạp: Thời gian tốt nhất O(n) khi giỏ gần xếp theo mã, xấu nhất O(n^2); bộ nhớ phụ O(n) cho hai bản sao.
    """
    if len(cart_a) != len(cart_b):
        return False
    copy_a = cart_a[:]
    copy_b = cart_b[:]
    _insertion_sort(copy_a)
    _insertion_sort(copy_b)
    for idx in range(len(copy_a)):
        if copy_a[idx] != copy_b[idx]:
            return False
    return True


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn (same_items_v2 - Insertion sort).

    Ý tưởng: Kiểm tra số món trước (O(1)), sau đó gọi same_items_v2 để đối soát nội dung giỏ.
    Độ phức tạp: Thời gian tốt nhất O(n) với giỏ gần xếp sẵn, xấu nhất O(n^2); bộ nhớ phụ O(n).
    """
    len_a = len(cart_a)
    len_b = len(cart_b)
    if len_a != len_b:
        return f"Lệch số món: ứng dụng {len_a}, web {len_b}"
    if same_items_v2(cart_a, cart_b):
        return f"Khớp {len_a} món"
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)
