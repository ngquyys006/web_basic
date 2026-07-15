# 📋 Ứng dụng Todo List (Quản lý công việc cá nhân)

## 1. Giới thiệu

**Todo List** là ứng dụng web quản lý công việc cá nhân dành cho nhiều người dùng. Mỗi người dùng sau khi đăng ký tài khoản có thể tạo, xem, đánh dấu hoàn thành và xóa các công việc của riêng mình. Dữ liệu được隔离 hoàn toàn giữa các user, đảm bảo mỗi người chỉ thấy công việc của chính họ.

Ứng dụng được xây dựng theo mô hình **Flask App Factory**, sử dụng **SQLAlchemy 2.0** với cú pháp `Mapped` / `mapped_column` hiện đại, tích hợp **Flask-Login** cho xác thực người dùng qua session.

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
- **Đăng ký tài khoản**: Tạo tài khoản với username + password. Mật khẩu được băm bằng `generate_password_hash` (PBKDF2-SHA256).
- **Đăng nhập / Đăng xuất**: Session được quản lý an toàn qua Flask-Login với cookie đã ký (signed cookie).
- **Bảo vệ route**: Mọi route liên quan đến dữ liệu (xem, thêm, sửa, xóa) đều được bảo vệ bởi decorator `@login_required`.

### 📝 Quản lý công việc (CRUD)
- **Thêm công việc**: Form nhập tiêu đề công việc.
- **Xem danh sách**: Hiển thị tất cả công việc của người dùng, kèm trạng thái hoàn thành.
- **Đánh dấu hoàn thành**: Chuyển trạng thái giữa "Đã làm" / "Chưa làm" qua route `/toggle/<id>`.
- **Xóa công việc**: Xóa vĩnh viễn một công việc khỏi danh sách.

### 🔒 Phân quyền dữ liệu
- Mọi truy vấn đều lọc theo `Task.id_user == current_user.id`, đảm bảo **mỗi user chỉ thao tác được trên dữ liệu của chính mình**.
- Ngăn chặn **IDOR (Insecure Direct Object Reference)** – dù cố tình thay đổi ID trên URL, người dùng cũng không thể truy cập công việc của người khác.

### 🎨 Giao diện
- Thiết kế tối giản, tập trung vào trải nghiệm người dùng.
- Thông báo flash (thành công/lỗi) sau mọi thao tác.
- Hiển thị trạng thái rỗng khi chưa có công việc nào.

---

## 4. Kiến trúc cơ sở dữ liệu

### `user`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `username` | String(200) | NOT NULL |
| `password` | String(200) | NOT NULL (đã băm) |

### `task`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `title` | String(200) | NOT NULL |
| `completed` | Boolean | DEFAULT `false` |
| `id_user` | Integer | Foreign Key → `user.id`, NOT NULL |

**Quan hệ:** `User` 1 - N `Task` (một user có nhiều task, mỗi task thuộc về một user).

---

## 5. Điểm nổi bật về kỹ thuật

- **App Factory Pattern**: Hàm `create_app()` cho phép khởi tạo nhiều instance (dev, test, production) một cách linh hoạt.
- **SQLAlchemy 2.0 Style**: Sử dụng `DeclarativeBase`, `Mapped`, `mapped_column` và các hàm `select()` / `delete()` thay vì cú pháp legacy `db.session.query()`.
- **Instance Config**: File cấu hình riêng (`instance/config.py`) chứa `SECRET_KEY` và `SQLALCHEMY_DATABASE_URI`, tách biệt khỏi mã nguồn – phù hợp triển khai thực tế.
- **Chống SQL Injection**: Toàn bộ truy vấn sử dụng ORM parameterized, không có raw SQL.
- **Chống XSS**: Jinja2 auto-escaping được bật mặc định, ngăn chặn tấn công chèn script.
