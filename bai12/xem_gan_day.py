"""Mục \"Sản phẩm đã xem gần đây\" trên ứng dụng Tiki, dùng deque có giới hạn."""

from collections import deque


class RecentlyViewed:
    """Giữ tối đa limit sản phẩm đã xem gần nhất, mới nhất trước."""

    def __init__(self, limit):
        self._validate_limit(limit)
        self._limit = limit
        self._items = deque(maxlen=limit)  # Bên trái là mới nhất.

    @staticmethod
    def _validate_limit(limit):
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")

    def view(self, product):
        """Chuẩn hóa mã, bỏ qua mã rỗng và đưa sản phẩm vừa xem lên đầu."""
        code = str(product).strip().upper()
        if not code:
            return
        # Tìm và xóa mã cũ: O(N); N nhỏ nên chi phí bị giới hạn.
        if code in self._items:
            self._items.remove(code)
        # appendleft là O(1); maxlen tự loại sản phẩm cũ nhất ở bên phải.
        self._items.appendleft(code)

    def items(self):
        """Trả về list mã sản phẩm, mới nhất trước."""
        return list(self._items)

    def set_limit(self, limit):
        """Đổi giới hạn; khi giảm chỉ giữ lại các sản phẩm mới nhất."""
        self._validate_limit(limit)
        # maxlen bất biến: tạo deque mới, giữ tối đa limit phần tử đầu.
        self._items = deque(list(self._items)[:limit], maxlen=limit)
        self._limit = limit

    def clear(self):
        """Xóa toàn bộ lịch sử xem, giữ nguyên giới hạn."""
        self._items.clear()


if __name__ == "__main__":
    history = RecentlyViewed(3)
    for product in ("SP01", "sp02", " SP03 ", "SP04", "SP02", "   "):
        history.view(product)
        print(f"Xem {product!r:9} -> {history.items()}")
    history.set_limit(2)
    print("Giới hạn 2:", history.items())
    history.set_limit(5)
    history.view("SP09")
    print("Giới hạn 5, xem SP09:", history.items())
