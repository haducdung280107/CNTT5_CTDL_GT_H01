# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Hà Đức Dũng
- **Lớp:** CNTT5
- **Link repository:**
- **Hệ điều hành (Windows/macOS):** macOS
- **Phiên bản Python (gõ `python --version`):** 3.18

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n) | Vòng lặp `for` duyệt tuần tự tối đa qua toàn bộ `n` phần tử của `ds_don_giat` khi mã đơn ở cuối danh sách hoặc không có trong danh sách. |
| loc_trung | O(n^2) | Vòng lặp ngoài chạy `n` lần và ở mỗi bước, phép kiểm tra `not in ket_qua` phải duyệt tuyến tính qua `ket_qua` có tối đa đến `n` phần tử khi các mã không trùng nhau. |
| goi_het | O(n^2) | Vòng lặp `while` chạy `n` lần và mỗi lần gọi `ds_cho.pop(0)` phải dịch chuyển tất cả các phần tử còn lại sang trái một vị trí. |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
CC
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Điều kiện dừng chỉ kiểm tra `len(ma) == 1` mà bỏ sót trường hợp chuỗi rỗng `len(ma) == 0`, nên với mã đối xứng độ dài chẵn sau khi cắt hai đầu `ma[1:-1]` sẽ truyền chuỗi rỗng `""` vào lần gọi đệ quy tiếp theo và truy cập `ma[0]` gây lỗi `IndexError`.
