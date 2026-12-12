# Bài nộp: Publisher–Subscriber với RabbitMQ

## Nội dung gói
- Bốn chương trình chính: publisher `register.py` và ba consumer Email, Học phí, Thời khóa biểu.
- `common.py` dùng chung topology RabbitMQ; `statistics_service.py` là consumer mở rộng cho câu 4.
- `docker-compose.yml`, `requirements.txt`, câu trả lời và ảnh bằng chứng trong `evidence/`.

## Chạy thử
Yêu cầu Python 3.9+ và Docker Desktop đang chạy.

```powershell
python -m pip install -r requirements.txt
docker compose up -d
```

Mở các terminal riêng trong thư mục này để chạy:

```powershell
python email_service.py
python tuition_service.py
python timetable_service.py
python statistics_service.py
```

Gửi một sự kiện đăng ký:

```powershell
python register.py SV001 CS101 3 --notification-id DEMO-01
```

Mặc định phí là 1.000.000 đồng/tín chỉ; có thể đổi bằng biến `PRICE_PER_CREDIT`. Dịch vụ Thống kê là phần mở rộng dùng để minh họa câu 4.

## Ghi chú
Không đưa `tuition.db` vào gói nộp để tránh mang theo dữ liệu chạy thử. Khi khởi chạy, chương trình tự tạo database này.
