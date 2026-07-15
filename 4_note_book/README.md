# 📝 Ứng dụng Ghi chú (Note Book)

## 1. Giới thiệu

**Note Book** là ứng dụng web ghi chú cá nhân dành cho nhiều người dùng. Người dùng có thể đăng ký tài khoản, tạo ghi chú với tiêu đề và nội dung, xem chi tiết từng ghi chú, và xóa ghi chú khi không còn cần thiết. Dữ liệu ghi chú được phân tách hoàn toàn giữa các user.

Ứng dụng được xây dựng với Flask, sử dụng **SQLAlchemy 2.0** với cú pháp `Mapped` / `mapped_column` hiện đại, tích hợp Flask-Login, và thiết kế giao diện tinh gọn với Google Fonts (Inter).

---

## 2. Công nghệ sử dụng

| Công nghệ | Phiên bản | Vai trò |
|---|---|---|
| **Python** | 3.x | Ngôn ngữ lập trình |
| **Flask** | 3.1.3 | Web framework |
| **Flask-SQLAlchemy** | — | ORM – tương tác cơ sở dữ liệu |
| **Flask-Login** | — | Quản lý session & xác thực người dùng |
| **SQLAlchemy** | — | Core ORM (cú pháp 2.0) |
| **Werkzeug** | 3.1.8 | Băm và kiểm tra mật khẩu |
| **Jinja2** | — | Template engine |
| **Google Fonts (Inter)** | — | Kiểu chữ hiện đại, dễ đọc |
| **SQLite** | — | Cơ sở dữ liệu (file `instance/note.db`) |

---

## 3. Tính năng chính

### ✅ Xác thực & Bảo mật
- **Đăng ký tài khoản**: Username duy nhất, mật khẩu được băm bằng PBKDF2-SHA256.
- **Đăng nhập / Đăng xuất**: Session an toàn, cookie đã ký.
- **Bảo vệ route**: Tất cả route ghi chú được bảo vệ bởi `@login_required`.

### 📝 Quản lý ghi chú
- **Thêm ghi chú**: Nhập tiêu đề (tối đa 100 ký tự) + nội dung (tối đa 500 ký tự).
- **Xem danh sách ghi chú**: Trang chủ hiển thị tất cả ghi chú (ID, tiêu đề, thời gian tạo).
- **Xem chi tiết ghi chú**: Route `/note/<id>` hiển thị đầy đủ tiêu đề và nội dung.
- **Xóa ghi chú**: Xóa vĩnh viễn một ghi chú.

### 🔒 Phân quyền dữ liệu
- Mọi truy vấn đều lọc theo `Note.user_id == current_user.id`.
- Người dùng không thể xem hoặc xóa ghi chú của người khác dù cố tình thay đổi ID trên URL.

### 🎨 Giao diện
- Thiết kế tối giản, hiện đại với CSS custom properties.
- Card shadow, gradient button, hiệu ứng hover.
- Responsive, tập trung nội dung với `max-width: 560px`.
- Thông báo flash dạng toast cho phản hồi người dùng.

---

## 4. Kiến trúc cơ sở dữ liệu

### `user`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `username` | String(50) | UNIQUE, NOT NULL |
| `password` | String(256) | NOT NULL (đã băm) |

### `note`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `title` | String(100) | NOT NULL |
| `content` | String(500) | NOT NULL |
| `time` | DateTime | DEFAULT `datetime.now` |
| `user_id` | Integer | Foreign Key → `user.id` |

**Quan hệ:** `User.notes` ↔ `Note.user` (một user có nhiều note).

---

## 5. Điểm nổi bật về kỹ thuật

- **App Factory Pattern**: `create_app()` với `instance_relative_config=True` – chuẩn kiến trúc Flask cho khả năng mở rộng.
- **SQLAlchemy 2.0 Mapping**: Sử dụng `DeclarativeBase`, `Mapped`, `mapped_column` với type annotation – code rõ ràng, tận dụng tối đa type hint của Python.
- **Instance-config riêng biệt**: File `instance/config.py` chứa `SECRET_KEY` và cấu hình database, không bị đẩy lên Git.
- **Quan hệ ORM hai chiều (`relationship`)**: Cho phép truy xuất `user.notes` và `note.user` một cách tự nhiên.
- **Chống SQL Injection**: Toàn bộ truy vấn qua ORM – không có raw SQL.
- **Chống XSS**: Jinja2 auto-escaping bảo vệ nội dung ghi chú khỏi tấn công chèn script.
- **Kiến trúc thư mục sạch**: Tách biệt rõ ràng giữa models, routes, templates và static files.
