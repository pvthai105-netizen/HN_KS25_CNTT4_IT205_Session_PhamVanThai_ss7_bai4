# đầu tiên em cho người dùng nhập số lượng phiếu đăng ký cần xử lý thông qua biến total_form
# sau đó kiểm tra nếu số lượng phiếu nhỏ hơn hoặc bằng 0 thì in ra thông báo dữ liệu không hợp lệ và kết thúc chương trình
# nếu dữ liệu hợp lệ thì dùng vòng lặp for để cho người dùng nhập lần lượt từng phiếu đăng ký
# mỗi lần lặp sẽ tương ứng với một phiếu đăng ký riêng biệt
# sau đó em dùng biến raw_data để nhận dữ liệu người dùng nhập vào và dùng strip() để xóa khoảng trắng thừa ở đầu và cuối chuỗi
# tiếp theo em dùng split("|") để tách chuỗi lớn thành 4 phần dữ liệu nhỏ gồm: họ tên học viên, tên khóa học, mã học viên và email
# dữ liệu sau khi tách sẽ được lưu vào biến parts dưới dạng list
# tiếp theo em kiểm tra nếu số lượng phần tử trong parts khác 4 thì chứng tỏ dữ liệu nhập vào không đúng định dạng đề bài yêu cầu
# lúc này em dùng continue để bỏ qua phiếu hiện tại và chuyển sang phiếu tiếp theo
# sau đó em tạo các biến nhỏ như student_name, course_name, student_id và email để lưu từng phần dữ liệu riêng biệt
# đồng thời em chuẩn hóa dữ liệu theo yêu cầu đề bài
# student_name dùng title() để viết hoa chữ cái đầu mỗi từ
# course_name dùng title() để chuẩn hóa tên khóa học
# student_id dùng upper() để chuyển toàn bộ sang in hoa
# email dùng lower() để chuyển toàn bộ sang chữ thường
# tiếp theo em kiểm tra email hợp lệ bằng cách dùng toán tử in để kiểm tra xem email có chứa ký tự @ hay không
# nếu không chứa @ thì in ra thông báo email không hợp lệ và dùng continue để bỏ qua phiếu hiện tại
# sau đó em kiểm tra độ dài mã học viên thông qua hàm len()
# nếu mã học viên có độ dài nhỏ hơn 5 thì in ra thông báo không hợp lệ và bỏ qua phiếu hiện tại
# tiếp theo em tạo mã xác nhận thông qua f-string
# em nối student_id với tên khóa học đã được chuyển sang in hoa đồng thời dùng replace(" ", "-") để thay khoảng trắng trong tên khóa học thành dấu -
# giúp mã xác nhận đúng định dạng đề bài yêu cầu
# cuối cùng em in ra toàn bộ dữ liệu đã được chuẩn hóa gồm: họ tên học viên, khóa học, mã học viên, email và mã xác nhận

total_form = int(input("Nhập số lượng phiếu đăng ký: "))
if total_form <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:
    for i in range(total_form):
        print(f"\n===== PHIẾU ĐĂNG KÝ {i + 1} =====")

        raw_data = input("Nhập thông tin đăng ký: ").strip()

        parts = raw_data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = f"{student_id}_{course_name.upper().replace(' ', '-')}"
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")