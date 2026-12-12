# Bài tập Publisher–Subscriber với RabbitMQ

## Câu 1
Cos. Khi sinh viên đăng ký một môn, `register.py` phát một sự kiện lên fanout exchange `course.registration`. Exchange gửi một bản sao đến từng queue riêng (`course.email`, `course.tuition`, `course.timetable`), nên cả Email, Học phí và Thời khóa biểu đều nhận được cufng thông báo. 
## Câu 2
Nếu cả ba chương trình cùng đọc một queue, chúng là các competing consumers: mỗi message được giao cho một consumer để xử lý, thay vì được gửi đến cả ba. Thử nghiệm với queue `course.shared` cho thấy các ID `Q2-01` đến `Q2-06` được chia giữa các chươngg trình. Muốn tất cả dịch vuj nhận từng sự kiện, mỗi dịch vụ cần queue riêng được bind vào fanout exchange. 
## Câu 3
Có, trong thử nghiệm này Học phí nhận đủ cả năm thông báo sau khi được khởi động lại. Queue `course.tuition` được khaai báo durable, message được publish persistent, và consumer dùng manual ack sau khi xử lý. Nếu queue hoặc message không bền vững, cần cấu hình durable queue, persistent delivery và ack phù hợp để tránh mất message. 

## Câu 4
Không cần sửa chương trình Đăng ký. Có thể thêm consumer Thống kê với queue `course.statistics` rồi bind queue đó vào exchange `course.registration`. Publisher tiếp tục phát cùng loại sự kiện; dịch vụ mơis độc lập nhận bản sao.

## Câu 5
Nếu xử lý mỗi lần nhận bằng cách cộng tiền ngayy, thông báo gửi lại có thể làm học phí bị cộng hai lần. Chương trình này dùng `notification_id` làm khóa duy nhất trong SQLite và ghi trong transaction, nên cùng một ID chỉ đượcc tính một lần; khi retry cùng sự kiện, Học phí bỏ qua bản trùng. 