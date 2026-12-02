# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Danh sách nhân viên (list), lựa chọn (str) | Bảng theo thứ tự gốc hoặc xếp hạng doanh số giảm dần | Doanh số bằng nhau giữ nguyên thứ tự tương đối. Bảng rỗng: Chưa có nhân viên nào. |
| 2 (2 thao tác) | Mã nhân viên (str), doanh số cộng thêm (số nguyên dương) | Thông báo cập nhật doanh số hoặc xóa nhân viên thành công | Lỗi: Không có nhân viên <MÃ> hoặc Lỗi: Doanh số phải là số nguyên dương |
| 3 | Danh sách nhân viên (list) | Thông tin nhân viên có doanh số cao nhất và thấp nhất | Doanh số bằng nhau lấy người đứng trước. Bảng rỗng: Chưa có nhân viên nào. |
| 4 (2 thống kê) | Lựa chọn (str), ngưỡng KPI (số nguyên dương) | Số nhân viên đạt KPI hoặc doanh số trung bình có một chữ số thập phân | Lỗi: Ngưỡng KPI phải là số nguyên dương. Bảng rỗng: Chưa có nhân viên nào. |
| Menu chính, menu phụ | Lựa chọn (str) | Thực hiện chức năng tương ứng | Menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Menu phụ: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

```text
BẮT ĐẦU

    Khởi tạo bảng nhân viên bằng make_staff()

    LẶP LIÊN TỤC:

        Hiển thị menu chính
        Nhập lựa chọn

        NẾU chọn 1:
            Kiểm tra bảng có rỗng không
            Hiển thị menu phụ

            NẾU chọn cách xem 1:
                In bảng theo thứ tự ban đầu

            NẾU chọn cách xem 2:
                Tạo danh sách xếp hạng giảm dần
                In danh sách xếp hạng
                Giữ nguyên bảng gốc

        NẾU chọn 2:
            Hiển thị menu phụ cập nhật

            NẾU chọn thao tác 1:
                Nhập mã nhân viên
                Nhập doanh số cộng thêm
                Kiểm tra dữ liệu
                Cộng doanh số cho nhân viên
                In kết quả cập nhật

            NẾU chọn thao tác 2:
                Nhập mã nhân viên
                Kiểm tra mã tồn tại
                Xóa nhân viên
                In thông báo thành công

        NẾU chọn 3:
            NẾU bảng rỗng:
                In thông báo chưa có nhân viên
            NGƯỢC LẠI:
                Tìm cao nhất và thấp nhất
                trong cùng một vòng lặp
                In thông tin hai nhân viên

        NẾU chọn 4:
            Kiểm tra bảng có rỗng không
            Hiển thị menu phụ thống kê

            NẾU chọn thống kê 1:
                Nhập ngưỡng KPI
                Kiểm tra ngưỡng hợp lệ
                Đếm nhân viên có doanh số >= KPI
                In số nhân viên đạt KPI

            NẾU chọn thống kê 2:
                Tính tổng doanh số
                Chia cho số nhân viên
                Định dạng một chữ số thập phân
                Thay dấu chấm bằng dấu phẩy
                In doanh số trung bình

        NẾU chọn 5:
            In thông báo tạm biệt
            Thoát vòng lặp

        NẾU lựa chọn không hợp lệ:
            In thông báo lỗi tương ứng

        NẾU xảy ra ValueError:
            In thông báo lỗi
            Giữ nguyên dữ liệu

        Quay lại menu chính

KẾT THÚC
```

## 3. Xếp hạng: sort() hay sorted()
Nếu sử dụng sort():

```python
staff.sort(key=lambda employee: employee[2], reverse=True)
```

Danh sách nhân viên ban đầu sẽ bị thay đổi
thứ tự theo doanh số giảm dần.

Điều này vi phạm yêu cầu vì bảng gốc còn
được sử dụng để chấm công.

Giải pháp sử dụng sorted():

```python
result = sorted(
    staff,
    key=lambda employee: employee[2],
    reverse=True
)
```

Hàm sorted() tạo một list mới nên không
làm thay đổi thứ tự của bảng gốc.

Bảng doanh số ban đầu:

| Mã nhân viên | Họ tên | Doanh số |
|---|---|---|
| NV01 | Nguyễn Hải | 120 |
| NV02 | Trần Mai | 95 |
| NV03 | Lê Phong | 150 |
| NV04 | Phạm Quỳnh | 95 |
| NV05 | Đỗ Khoa | 60 |

Bảng sau khi xếp hạng:

| Xếp hạng | Mã nhân viên | Doanh số |
|---|---|---|
| 1 | NV03 | 150 |
| 2 | NV01 | 120 |
| 3 | NV02 | 95 |
| 4 | NV04 | 95 |
| 5 | NV05 | 60 |

NV02 và NV04 có cùng doanh số 95 triệu.

Do sorted() là phương pháp sắp xếp ổn định
nên NV02 vẫn đứng trước NV04 trong bảng
xếp hạng.

Kết luận:

Chọn sorted() vì bảo đảm giữ nguyên thứ tự
bảng gốc và giữ thứ tự tương đối của những
nhân viên có doanh số bằng nhau.

## 4. Cao nhất và thấp nhất trong một lượt

Khởi tạo hai biến best và worst cùng tham
chiếu đến nhân viên đầu tiên trong bảng.

Sau đó duyệt danh sách đúng một lần.

Trong mỗi lượt:

- Nếu doanh số hiện tại lớn hơn doanh số
  của best thì cập nhật best.

- Nếu doanh số hiện tại nhỏ hơn doanh số
  của worst thì cập nhật worst.

Mã giả:

```text
NẾU staff rỗng:
    TRẢ VỀ (None, None)

best = staff[0]
worst = staff[0]

CHO mỗi employee trong staff:

    NẾU employee[2] > best[2]:
        best = employee

    NẾU employee[2] < worst[2]:
        worst = employee

TRẢ VỀ (best, worst)
```