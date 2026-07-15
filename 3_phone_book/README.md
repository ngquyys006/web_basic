# 📞 Ứng dụng Danh bạ điện thoại (Phone Book)

## 1. Giới thiệu

**Phone Book** là ứng dụng web quản lý danh bạ điện thoại cá nhân với giao diện **glassmorphism** hiện đại. Người dùng có thể đăng ký tài khoản, thêm danh bạ (tên + số điện thoại), tìm kiếm danh bạ theo tên, và xóa danh bạ. Toàn bộ giao diện và thông báo đều bằng tiếng Việt.

Ứng dụng được xây dựng với Flask, sử dụng SQLAlchemy 2.0 với truy vấn kiểu mới (2.0 style), và Flask-Login cho xác thực người dùng.

---

## 2. Công nghệ sử dụng

| Công nghệ | Phiên bản | Vai trò |
|---|---|---|
| **Python** | 3.x | Ngôn ngữ lập trình |
| **Flask** | 3.1.3 | Web framework |
| **Flask-SQLAlchemy** | 3.1.1 | ORM – tương tác cơ sở dữ liệu |
| **Flask-Login** | 0.6.3 | Quản lý session & xác thực người dùng |
| **SQLAlchemy** | 2.0.51 | Core ORM (cú pháp 2.0) |
| **Werkzeug** | 3.1.8 | Băm và kiểm tra mật khẩu |
| **Jinja2** | 3.1.6 | Template engine |
| **Font Awesome** | 6.5.0 | Thư viện icon (CDN) |
| **SQLite** | — | Cơ sở dữ liệu (file `instance/database.db`) |

---

## 3. Tính năng chính

### ✅ Xác thực & Bảo mật
- **Đăng ký tài khoản**: Mật khẩu được băm an toàn bằng `generate_password_hash`.
- **Đăng nhập / Đăng xuất**: Session an toàn với cookie đã ký.
- **Bảo vệ route**: `@login_required` trên toàn bộ route quản lý danh bạ.

### 📇 Quản lý danh bạ
- **Thêm danh bạ**: Nhập tên + số điện thoại. Kiểm tra trùng tên trong phạm vi user.
- **Xem danh sách**: Hiển thị tất cả danh bạ của người dùng.
- **Tìm kiếm danh bạ**: Tìm kiếm theo tên với chức năng **case-insensitive** (không phân biệt chữ hoa/chữ thường) sử dụng `ILIKE` của SQLAlchemy.
- **Xóa danh bạ**: Xóa vĩnh viễn với hộp thoại xác nhận JavaScript.

### 🔒 Phân quyền & Kiểm soát truy cập
- Mọi truy vấn danh bạ đều lọc theo `Phonebook.user_id == current_user.id`.
- Xóa danh bạ kiểm tra đồng thời cả `user_id` và `id`, ngăn chặn hoàn toàn tấn công IDOR.

### 🎨 Giao diện Glassmorphism
- Hiệu ứng kính mờ (frosted glass) với `backdrop-filter: blur(20px)`.
- Gradient nền tím chủ đạo.
- Thanh cuộn tùy chỉnh, hiệu ứng hover mượt mà.
- Thông báo flash với animation tự động ẩn.
- Responsive trên mọi thiết bị (breakpoints 600px và 400px).

---

## 4. Kiến trúc cơ sở dữ liệu

### `user`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `username` | String(100) | UNIQUE, NOT NULL |
| `password` | String(256) | NOT NULL (đã băm) |

### `phonebook`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `name` | String(100) | NOT NULL |
| `phone` | String(100) | NOT NULL |
| `user_id` | Integer | Foreign Key → `user.id` |

---

## 5. Điểm nổi bật về kỹ thuật

- **SQL `ILIKE` cho tìm kiếm không phân biệt hoa/thường**: Sử dụng `Phonebook.name.ilike(f'%{keyword}%')` giúp tìm kiếm linh hoạt, thân thiện với người dùng.
- **App Factory Pattern**: Cấu trúc mã nguồn sạch, dễ bảo trì, sử dụng `instance_relative_config`.
- **SQLAlchemy 2.0 Query Style**: Sử dụng `select()` và `delete()` thay vì `session.query()`.
- **Chống IDOR nâng cao**: Route delete kiểm tra đồng thời `user_id` và `id` – dù người dùng có đoán đúng ID danh bạ cũng không thể xóa danh bạ của người khác.
- **Xác nhận xóa bằng JavaScript**: Trải nghiệm người dùng tốt hơn, tránh thao tác nhầm.
- **Thiết kế UI hiện đại**: Áp dụng xu hướng glassmorphism, không sử dụng framework CSS bên ngoài (tự viết hoàn toàn).
