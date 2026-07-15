# 🗳️ Ứng dụng Bình chọn sản phẩm (VoteMaster)

## 1. Giới thiệu

**VoteMaster** là ứng dụng web bình chọn sản phẩm dành cho nhiều người dùng, với cơ chế **admin** quản lý tập trung. Người dùng thông thường có thể đăng ký tài khoản, xem danh sách sản phẩm, bình chọn kèm nhận xét và rút lại bình chọn. Admin có quyền thêm và xóa sản phẩm khỏi hệ thống.

Điểm đặc biệt của ứng dụng là cơ chế **giới hạn số lượt vote theo địa chỉ IP** (tối đa 10 vote/IP), bên cạnh cơ chế một người dùng chỉ vote được một lần cho mỗi sản phẩm.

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
| **Bootstrap 5** | — | UI framework (CDN) |
| **Bootstrap Icons** | — | Thư viện icon (CDN) |
| **Google Fonts (Inter)** | — | Kiểu chữ (CDN) |
| **SQLite** | — | Cơ sở dữ liệu (file `instance/database.db`) |

---

## 3. Tính năng chính

### ✅ Xác thực & Bảo mật
- **Đăng ký / Đăng nhập**: Băm mật khẩu an toàn, session qua Flask-Login.
- **Phân quyền Admin**: Route `/admin` và các thao tác quản lý sản phẩm chỉ dành cho user `admin`.
- **Bảo vệ route toàn diện**: `@login_required` trên mọi route ngoại trừ đăng ký/đăng nhập.

### 🗳️ Cơ chế bình chọn thông minh
- **Vote kèm nhận xét**: Người dùng viết mô tả ngắn (tối đa 200 ký tự) khi vote.
- **Một người dùng – một phiếu mỗi sản phẩm**: Không thể vote hai lần cho cùng một sản phẩm.
- **Rút lại vote**: Người dùng có thể xóa phiếu bầu của mình qua route `/delete_vote/<id>`.
- **Giới hạn theo IP**: Mỗi địa chỉ IP chỉ được vote tối đa 10 lần trên toàn hệ thống, ngăn chặn spam.

### 📊 Quản lý sản phẩm (Admin)
- **Thêm sản phẩm**: Admin thêm sản phẩm mới với tên duy nhất.
- **Xóa sản phẩm**: Xóa sản phẩm kèm toàn bộ vote liên quan (xóa cascade).
- **Bảng thống kê**: Xem danh sách tất cả sản phẩm và số lượng vote.

### 👁️ Giao diện người dùng
- **Trang chủ**: Hiển thị tất cả sản phẩm kèm số vote và tối đa 3 nhận xét gần nhất.
- **Modal vote**: Form vote dạng popup, focus tự động vào textarea.
- **Responsive & Glassmorphism**: Giao diện kính mờ, thích ứng mọi thiết bị.
- **Xác nhận JavaScript**: Xóa sản phẩm và xóa vote đều có hộp thoại xác nhận.
- **Flash messages tiếng Việt**: Thông báo rõ ràng, thân thiện.

---

## 4. Kiến trúc cơ sở dữ liệu

### `User`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `username` | String(100) | UNIQUE, NOT NULL |
| `password` | String(256) | NOT NULL (đã băm) |

### `Products`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `name` | String(100) | UNIQUE, NOT NULL |

### `Vote`
| Cột | Kiểu | Ràng buộc |
|---|---|---|
| `id` | Integer | Primary Key, auto-increment |
| `description` | String(200) | NOT NULL (nhận xét) |
| `addr` | String(200) | NOT NULL (địa chỉ IP) |
| `product_id` | Integer | Foreign Key → `products.id` |
| `user_id` | Integer | Foreign Key → `user.id` |

**Quan hệ:**
- `User.votes` ↔ `Vote.user`
- `Products.votes` ↔ `Vote.product`

---

## 5. Điểm nổi bật về kỹ thuật

- **IP Rate Limiting**: Giới hạn 10 vote/IP – cơ chế chống spam đơn giản nhưng hiệu quả dựa trên `request.remote_addr`.
- **Deduplication vote**: Route `/add/<id>` kiểm tra đồng thời `user_id` và `product_id` trước khi tạo vote mới, đảm bảo tính toàn vẹn dữ liệu.
- **Cascade delete khi xóa sản phẩm**: Xóa thủ công tất cả vote của sản phẩm trước khi xóa sản phẩm, tránh lỗi khóa ngoại.
- **Preview nhận xét gần nhất**: Trang chủ hiển thị tối đa 3 nhận xét mới nhất mỗi sản phẩm với chỉ báo "+N nhận xét khác".
- **Phân quyền admin bằng logic đơn giản**: Kiểm tra `current_user.username == 'admin'` – phù hợp với ứng dụng quy mô nhỏ.
- **Bootstrap 5 + Glassmorphism**: Kết hợp UI framework mạnh mẽ với thiết kế xu hướng, tạo giao diện vừa chuyên nghiệp vừa hiện đại.
- **JavaScript validation**: Kiểm tra form phía client với thuộc tính `data-validate` tùy chỉnh.
- **Focus trap trong modal**: Tự động focus vào textarea khi mở modal vote, cải thiện UX.
