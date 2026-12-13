# Phân tích và thiết kế RecentlyViewed

## 1. Input / Output

| Phương thức | Đầu vào | Kết quả / xử lý |
|---|---|---|
| `RecentlyViewed(limit)` | `limit: int` | Tạo lịch sử rỗng, tối đa `limit` mã. Chỉ nhận số nguyên dương; `0`, số âm, `2.5`, chuỗi và `bool` báo `ValueError("Giới hạn phải là số nguyên dương")`. |
| `view(product)` | Mã sản phẩm; chuẩn hóa bằng `str(...).strip().upper()` | Không trả giá trị (`None`). Mã rỗng bị bỏ qua; mã hợp lệ được đưa lên đầu, không trùng. |
| `items()` | Không có | Trả về `list` mã sản phẩm, mới nhất trước; không đổi deque. |
| `set_limit(limit)` | Số nguyên dương | Không trả giá trị. Giảm giới hạn giữ các mã mới nhất; tăng giới hạn giữ nguyên danh sách. Giới hạn sai báo cùng `ValueError`, lịch sử không đổi. |
| `clear()` | Không có | Không trả giá trị; xóa lịch sử, giữ giới hạn hiện tại. |

## 2. Thiết kế deque

- Chọn **đầu trái** (`left`) làm vị trí mới nhất; đầu phải (`right`) là cũ nhất.
- Dùng `appendleft()` để thêm lượt xem. Khi deque đầy, `maxlen` tự loại phần tử ở **đầu phải**, đúng là sản phẩm cũ nhất. Thêm nhầm ở đầu phải sẽ khiến `maxlen` loại đầu trái, tức loại sản phẩm mới nhất.
- `view` chuẩn hóa mã trước. Nếu mã đã có, xóa lần xuất hiện cũ bằng `remove()`, sau đó `appendleft()` để đưa lên đầu, không tạo mã trùng.
- Ví dụ giới hạn 3: xem `SP01`, `SP02`, `SP03`, `SP04` lần lượt được `['SP04', 'SP03', 'SP02']`. Xem lại `SP02`: xóa mã cũ rồi thêm đầu, được `['SP02', 'SP04', 'SP03']`.

## 3. Đổi giới hạn

`deque.maxlen` không thể thay đổi sau khi tạo. `set_limit` kiểm tra giới hạn trước, chuyển deque thành list tạm, lấy tối đa `limit` phần tử đầu rồi tạo deque mới với `maxlen=limit`. Giảm giới hạn giữ các sản phẩm mới nhất; tăng giới hạn giữ nguyên nội dung. Nếu giới hạn sai, kiểm tra xảy ra trước mọi thay đổi nên lịch sử không đổi.

## 4. Chi phí tìm sản phẩm đã xem

`code in deque` cần tối đa **N phép so sánh**; `remove(code)` cũng có thể duyệt tối đa N phần tử. Vì vậy thao tác kiểm tra và đưa lên đầu là O(N). Test dùng N = 20 cho 200.000 lượt xem vì mỗi lần chỉ tìm trong tối đa 20 mã; chi phí tuyến tính bị chặn ở mức nhỏ.

## 5. So sánh với list và `insert(0, ...)`

- Với list, `insert(0, ...)` phải dịch chuyển các phần tử hiện có, chi phí O(N) mỗi lần thêm. Xóa phần tử cũ và kiểm tra trùng cũng cần duyệt/dịch chuyển.
- Với deque, thêm đầu và tự loại phần tử cuối khi đầy là O(1). Tìm/xóa một mã đã tồn tại vẫn O(N).
- Deque phù hợp hơn cho thao tác thêm/xóa ở hai đầu; list phù hợp hơn khi cần truy cập theo chỉ số.

## 6. Bộ dữ liệu thử và kết quả

| # | Đầu vào / thao tác | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|
| 1 | Giới hạn 3; xem `A, B, C, D` | `['D', 'C', 'B']` | `['D', 'C', 'B']` |
| 2 | Giới hạn 3; xem `A, B, C, A` | `['A', 'C', 'B']` | `['A', 'C', 'B']` |
| 3 | Giới hạn 3; xem `sp01`, ` SP01 `, `   `, `''` | `['SP01']` | `['SP01']` |
| 4 | Giới hạn 1; xem `A`, rồi `B` | `['B']` | `['B']` |
| 5 | Giới hạn 4; xem `A, B, C, D`; giảm 2; tăng 3; xem `E, F` | `['F', 'E', 'D']` | `['F', 'E', 'D']` |
| 6 | Tạo/đổi giới hạn bằng `0`, `-1`, `2.5`, `'3'` | Báo `ValueError`; lịch sử không đổi | Đã kiểm tra bằng pytest |
| 7 | Xóa lịch sử rồi xem `B` | `['B']` | `['B']` |
| 8 | 200.000 lượt xem, giới hạn 20 | Hai mã đầu `['SP49', 'SP48']`, dưới 2 giây | Đã kiểm tra bằng pytest |

## 7. Độ phức tạp

Gọi N là giới hạn:

- `view`: O(N) khi tìm/xóa mã đã có; thêm đầu O(1), `maxlen` tự loại cuối O(1).
- `items`: O(N) để tạo list kết quả.
- `set_limit`: O(N) để sao chép và tạo deque mới.
- `clear`: O(N) để giải phóng các phần tử.

N mặc định là 20 nên các thao tác O(N) có chi phí nhỏ và bị giới hạn. Giải pháp bảo đảm đúng thứ tự, không trùng và bộ nhớ tối đa N sản phẩm.
