# 💰 Ứng dụng Sổ chi tiêu (Expense Book)

## 1. Giới thiệu

**Expense Book** là ứng dụng web quản lý chi tiêu cá nhân dành cho nhiều người dùng. Người dùng có thể đăng ký tài khoản, ghi chép các khoản chi tiêu kèm mô tả và số tiền, xem danh sách chi tiêu theo thứ tự thời gian, và xóa các khoản chi không cần thiết.

Ứng dụng được xây dựng trên nền tảng Flask với SQLAlchemy 2.0, sử dụng Flask-Login cho xác thực người dùng và thiết kế giao diện responsive, thân thiện với thiết bị di động.

---

## 2. Công nghệ sử dụng

| Công nghệ | Phiên bản | Vai trò |
|---|---|---|
| **Python** | 3.x | Ngôn ngữ lập trình |
| **Flask** | 3.1.3 | Web framework |
| **Flask-SQLAlchemy** | 3.1.1 | ORM – tương tác cơ sở dữ liệu |
| **Flask-Login** | 0.6.3 | Quản lý session & xác thực người dùng |
| **SQLAlchemy** | 2.0.50 | Core ORM (cú pháp 2.0) |
| **Werkzeug** | 3.1.8 | Băm và kiểm tra mật khẩu |
| **Jinja2** | 3.1.6 | Template engine |
| **SQLite** | — | Cơ sở dữ liệu (file `instance/database.db`) |

---

## 3. Tính năng chính

### ✅ Xác thực & Bảo mật
- **Đăng ký tài khoản**: Kiểm tra trùng lặp username, băm mật khẩu trước khi lưu.
- **Đăng nhập / Đăng xuất**: Session an toàn qua Flask-Login.
- **Bảo vệ route**: `@login_required` trên tất cả route cần xác thực.

### 💸 Quản lý chi tiêu
- **Thêm khoản chi**: Nhập mô tả + số tiền (định dạng số thực, bước nhảy 0.01).
- **Xem danh sách chi tiêu**: Bảng hiển thị theo thứ tự thời gian giảm dần, số tiền được định dạng theo chuẩn Việt Nam (dấu chấm phân cách hàng nghìn).
- **Xóa khoản chi**: Xóa vĩnh viễn một khoản chi với kiểm tra quyền sở hữu.

### 🔒 Phân quyền dữ liệu
- Mọi truy vấn chi tiêu đều lọc theo `Expense.user_id == current_user.id`, đảm bảo **cô lập dữ liệu hoàn toàn giữa các user**.

### 🎨 Giao diện
- Thiết kế responsive, tự động chuyển sang bố cục một cột trên thiết bị di động (breakpoint 768px).
- Theme màu tím chủ đạo, sử dụng CSS custom properties.
- Thông báo flash với phân loại thành công / lỗi.

---

## 4. Kiến trúc cơ sở dữ liệu

### `user`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `username` | String(150) | UNIQUE, NOT NULL |
| `password` | String(256) | NOT NULL (đã băm) |

### `expense`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `amount` | Float | NOT NULL |
| `description` | String(500) | NOT NULL |
| `date` | DateTime | DEFAULT `datetime.now` |
| `user_id` | Integer | Foreign Key → `user.id` |

---

## 5. Điểm nổi bật về kỹ thuật

- **App Factory Pattern**: Hàm `create_app()` chuẩn Flask best practice, dễ dàng mở rộng và kiểm thử.
- **SQLAlchemy 2.0 Mapped-column**: Sử dụng kiểu khai báo hiện đại `Mapped` / `mapped_column` với type annotation.
- **Instance Config Isolation**: Cấu hình riêng biệt trong `instance/config.py`, tránh lộ thông tin nhạy cảm khi đẩy mã nguồn lên GitHub.
- **Định dạng tiền tệ Việt Nam**: Sử dụng `"{:,.0f}".format(amount).replace(',', '.')` để hiển thị số tiền theo chuẩn Việt Nam.
- **Chống SQL Injection**: Toàn bộ truy vấn sử dụng ORM parameterized.
- **Tạo database tự động**: `db.create_all()` chạy khi khởi động, phù hợp với môi trường development.
