# ERD — <module>: kiến trúc dữ liệu

> **Cập nhật:** YYYY-MM-DD · **Trạng thái:** Nháp | Chờ duyệt | Đã duyệt
> **BRD liên kết:** [docs/brd/<module>.md](../brd/<module>.md) · **DBMS:** `[cần xác nhận: SQL Server | PostgreSQL | MySQL | ...]` (mặc định trung lập)

<!-- Chỉ viết khi có cờ --erd và BRD của module đã tồn tại. Nguồn là BRD (mục 4, 6, 7, 8); không dựng ngược từ source code, không dùng tên bảng / cột của hệ cũ. Xoá mọi chú thích HTML khi viết xong. -->

## 1. Phạm vi & nguồn
(Các thực thể thuộc module; thực thể của module khác chỉ nhắc ở mục 5, không thiết kế lại)

## 2. Sơ đồ ERD
```mermaid
erDiagram
    ENTITY_A ||--o{ ENTITY_B : "có"
    ENTITY_A {
        id PK
        ten
    }
```
<!-- Một sơ đồ gọn cho cả module; quá ~10 thực thể thì tách theo cụm. Cần sơ đồ phức tạp hơn: dùng nqdev-system-design-diagram. -->

## 3. Thực thể
| Thực thể | Mô tả nghiệp vụ | Thoả BR | Ghi chú |
|---|---|---|---|
| | | BR-<MODULE>-001 | |

## 4. Thuộc tính
### 4.x <Thực thể>
| Cột | Kiểu logic | Null | Khoá / ràng buộc | PII? | Thoả BR | Ghi chú |
|---|---|---|---|---|---|---|
| id | `[cần xác nhận: kiểu]` | Không | PK | Không | | |

<!-- Kiểu dữ liệu, độ dài, mặc định không có trong BRD thì ghi [cần xác nhận], không tự chọn. -->

## 5. Quan hệ
| Từ | Đến | Số lượng (1-1, 1-n, n-n) | Bắt buộc? | Xoá/sửa lan truyền | Thoả BR |
|---|---|---|---|---|---|

(Quan hệ n-n: nêu bảng trung gian ở mục 3. Quan hệ tới module khác: trỏ hợp đồng ở BRD mục 9, không sở hữu dữ liệu của module đó)

## 6. Ràng buộc toàn vẹn & quy tắc dữ liệu
| Quy tắc | Áp dụng cho | Thoả BR / AC |
|---|---|---|

(Duy nhất, miền giá trị, trạng thái hợp lệ và chuyển trạng thái, lấy từ BRD mục 6 và 7)

## 7. Index & truy vấn chính
| Truy vấn / màn hình | Cột lọc, sắp xếp | Index đề xuất | Căn cứ |
|---|---|---|---|

<!-- Không có số liệu sản lượng thì ghi [cần xác nhận: sản lượng], không tự ước lượng. -->

## 8. Vòng đời dữ liệu & dữ liệu cá nhân
| Thực thể | Giữ bao lâu | Xoá mềm / cứng | Chứa PII | Nguồn |
|---|---|---|---|---|

(Khớp BRD mục 8 và 11)

## 9. Ma trận truy vết
| BR | Thực thể | Quan hệ | AC |
|---|---|---|---|

<!-- Mỗi BR có dữ liệu phải có ít nhất một thực thể; mỗi thực thể và quan hệ trỏ về BR có thật. -->

## 10. Câu hỏi mở
| # | Câu hỏi | Hỏi ai | Chặn thực thể / BR nào |
|---|---|---|---|

## 11. Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
