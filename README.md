# CloudTask - Cloud Computing Project

## 1. Giới thiệu

CloudTask là ứng dụng web quản lý công việc cá nhân,
được xây dựng phục vụ đồ án môn Cloud Computing.

Ứng dụng giúp người dùng tạo, quản lý và theo dõi
trạng thái công việc của mình.

## 2. Công nghệ sử dụng

- Frontend: HTML, CSS, JavaScript.
- Backend: Python Flask.
- Database: PostgreSQL 16.
- ORM: SQLAlchemy.
- Web Server: Gunicorn.
- Container: Docker.
- Container Orchestration: Docker Compose.
- Security: Password Hashing, Session, CSRF Protection.
- Source Control: GitHub.
- Cloud Platform: Dự kiến sử dụng Render.

## 3. Chức năng chính

- Đăng ký tài khoản.
- Đăng nhập và đăng xuất.
- Thêm công việc.
- Hiển thị danh sách công việc.
- Chỉnh sửa công việc.
- Xóa công việc.
- Cập nhật trạng thái công việc.
- Lọc công việc theo trạng thái.
- Kiểm tra trạng thái hệ thống qua API /health.

## 4. Kiến trúc hệ thống

Browser
   |
   v
Docker Container - Flask + Gunicorn
   |
   v
SQLAlchemy + psycopg
   |
   v
Docker Container - PostgreSQL
   |
   v
Docker Volume - postgres_data

## 5. Cấu trúc thư mục

```text
CloudTask/
├── backend/
│   ├── static/
│   │   └── style.css
│   ├── templates/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   └── edit_task.html
│   ├── app.py
│   └── models.py
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 6. Yêu cầu môi trường

- Docker Desktop.
- Docker Compose.
- Git.
- Trình duyệt web.

## 7. Hướng dẫn chạy ứng dụng

### Bước 1: Tải mã nguồn

Clone repository GitHub của dự án về máy.

### Bước 2: Cấu hình biến môi trường

Sao chép file .env.example thành file .env.

Thay đổi mật khẩu database và SECRET_KEY
bằng các giá trị bí mật riêng.

Không đưa file .env lên GitHub.

### Bước 3: Build và chạy ứng dụng

```bash
docker compose up -d --build
```

### Bước 4: Truy cập website

http://localhost:8080

### Bước 5: Kiểm tra trạng thái hệ thống

http://localhost:8080/health

Kết quả mong đợi:

```json
{
    "database": "connected",
    "status": "healthy"
}
```

## 8. Các câu lệnh Docker

Kiểm tra trạng thái container:

```bash
docker compose ps
```

Xem log ứng dụng:

```bash
docker compose logs web
```

Xem log database:

```bash
docker compose logs db
```

Theo dõi tài nguyên:

```bash
docker stats
```

Khởi động lại hệ thống:

```bash
docker compose restart
```

Dừng hệ thống:

```bash
docker compose down
```

## 9. Cơ sở dữ liệu

Ứng dụng sử dụng hai bảng:

- users: Lưu thông tin tài khoản người dùng.
- tasks: Lưu thông tin công việc.

Hai bảng có quan hệ một - nhiều (1:N).

Dữ liệu PostgreSQL được lưu trữ bằng Docker Volume
để duy trì dữ liệu khi container được tạo lại.

## 10. Bảo mật

- Mật khẩu được băm trước khi lưu vào database.
- Thông tin bí mật được lưu trong biến môi trường.
- Sử dụng Session để quản lý đăng nhập.
- Sử dụng CSRF Token để bảo vệ biểu mẫu.
- Người dùng chỉ được truy cập công việc của mình.
- Không công khai cổng PostgreSQL.
- Không đưa file .env lên GitHub.

## 11. Triển khai Cloud

Trạng thái: Chưa triển khai.

Thông tin URL công khai, dịch vụ Cloud,
monitoring và chi phí sẽ được cập nhật
sau khi triển khai thành công.

## 12. Thành viên nhóm

| STT | Họ và tên | Mã sinh viên | Nhiệm vụ |
|-----|-----------|--------------|----------|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

## 13. Môn học

Cloud Computing - Trường Đại học Việt Nhật (VJU).
## Triển khai trên Cloud Computing

### Thông tin máy chủ

- Nhà cung cấp: CloudFly (Việt Nam).
- Hệ điều hành: Ubuntu 24.04 LTS.
- CPU: 2 vCPU.
- RAM: 4 GB.
- SSD: 60 GB.
- Website demo: https://103.179.188.209
- Thời gian dùng thử: 23/12/2026 - 26/12/2026.
- Chi phí thuê máy chủ trong thời gian dùng thử: 0 VNĐ.

Website được triển khai phục vụ buổi bảo vệ đồ án
ngày 24/12/2026. Đường dẫn có thể ngừng hoạt động
sau khi kết thúc buổi bảo vệ.

### Kiến trúc hệ thống

Internet
    |
HTTPS - Port 443
    |
UFW Firewall
    |
Nginx Reverse Proxy
    |
Flask + Gunicorn (Docker Container)
    |
PostgreSQL 16 (Docker Container)
    |
Docker Persistent Volume

### Bảo mật hệ thống

- Xác thực SSH bằng khóa ED25519.
- Vô hiệu hóa đăng nhập SSH bằng mật khẩu.
- Sử dụng UFW Firewall.
- Sử dụng chứng chỉ SSL/TLS Let's Encrypt.
- Chuyển hướng HTTP sang HTTPS.
- Bảo vệ Cookie bằng Secure, HttpOnly, SameSite.
- Bảo vệ biểu mẫu bằng CSRF Token.
- Quản lý thông tin bí mật bằng biến môi trường.
- Không công khai cổng PostgreSQL.

Khi triển khai sau Nginx HTTPS, thiết lập
CLOUD_HTTPS=1 trong file .env.
Không bật tùy chọn này khi chạy HTTP trên localhost.

### Monitoring và Logging

Các công cụ giám sát:

- lscpu: Kiểm tra CPU.
- free -h: Kiểm tra RAM.
- df -h: Kiểm tra dung lượng ổ cứng.
- uptime: Kiểm tra tải hệ thống.
- docker stats: Giám sát tài nguyên Container.
- docker compose logs: Kiểm tra nhật ký Container.
- Nginx Access Log: Theo dõi truy cập website.

### Kết quả giám sát thực tế

- CPU Web Container: 0.02%.
- RAM Web Container: 61.62 MiB.
- CPU Database Container: 0.00%.
- RAM Database Container: 22.2 MiB.
- Tổng RAM hai Container: 83.82 MiB.
- Dung lượng ổ cứng đã sử dụng: 7%.

Các thông số được đo tại thời điểm hệ thống
có tải thấp, không phải kết quả kiểm thử tải lớn.

### Backup và Recovery

- Sao lưu PostgreSQL bằng pg_dump.
- Phục hồi dữ liệu bằng pg_restore.
- Kiểm thử phục hồi trên cơ sở dữ liệu riêng.
- Lưu bản sao lưu về máy tính bằng SCP.
- Kiểm tra dữ liệu sau khi tạo lại Container.

### Khả năng tự động phục hồi

Docker Compose sử dụng chính sách:

restart: unless-stopped

Hệ thống đã được kiểm thử sau khi khởi động
lại Cloud Server. Hai Container tự động hoạt động
trở lại và Health Check trả về trạng thái healthy.

### Hạn chế và hướng phát triển

- Máy chủ dùng thử có thời hạn.
- Hệ thống hiện triển khai trên một Cloud Server.
- Chưa triển khai Load Balancing và Auto Scaling.
- Chưa thực hiện kiểm thử tải lớn.
- Có thể phát triển CI/CD và sao lưu định kỳ.