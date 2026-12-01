Phân tích và thiết kế khung giờ cao điểm

Câu 1. Đầu vào và đầu ra

parse_hour(text) nhận một chuỗi str. Chuỗi HH:MM hợp lệ trả về giờ kiểu int từ 0 đến 23. Chuỗi " 09:05 " trả về 9 và "00:05" trả về 0. Chuỗi sai định dạng, có giờ hoặc phút ngoài phạm vi, rỗng hoặc chỉ chứa khoảng trắng trả về None.

count_by_hour(times) nhận danh sách chuỗi list[str]. Hàm trả về bộ (list 24 số nguyên, số dòng lỗi kiểu int). Dòng hợp lệ có khoảng trắng vẫn được đếm vào đúng ô, kể cả giờ 0. Dòng sai chỉ tăng bộ đếm lỗi. Nếu hai giờ có số đơn bằng nhau, cả hai ô giữ giá trị đếm của mình. Với danh sách rỗng, cả 24 ô đều bằng 0 và số dòng lỗi bằng 0. Với danh sách toàn dòng lỗi, cả 24 ô đều bằng 0 và số dòng lỗi bằng độ dài danh sách.

peak_hour_message(times) nhận cùng kiểu đầu vào và trả về str ghi khung giờ, số đơn và số dòng lỗi. Dòng có khoảng trắng hợp lệ vẫn góp vào số đơn. Hai giờ bằng nhau thì chọn giờ sớm hơn. Giờ một chữ số được hiển thị với hai chữ số, ví dụ 00:00 - 00:59 hoặc 08:00 - 08:59. Nếu danh sách rỗng hoặc toàn lỗi, hàm trả về “Chưa có đơn hàng hợp lệ. Bỏ qua N dòng lỗi.” với N lần lượt bằng 0 hoặc bằng số dòng đã nhận.

Câu 2. Vì sao chỉ cần 24 ô đếm

Mỗi đơn hợp lệ thuộc đúng một trong 24 giờ. Chỉ số của ô là giờ đặt đơn. Khi đọc một dòng hợp lệ, tăng ô tương ứng thêm 1. Khi hết dữ liệu, ô lớn nhất cho biết số đơn cao nhất và chỉ số của nó cho biết giờ cao điểm. Phút đặt và thứ tự đơn không ảnh hưởng đến kết quả.

Các ô khác 0 sau khi xử lý danh sách times trong kịch bản mẫu.

Giờ     [09] [13] [20] [21]
Số đơn   [1]  [2]  [3]  [2]

20 ô còn lại bằng 0. Có 8 đơn hợp lệ và 3 dòng lỗi là "24:10", "07:60" và "9:05".

Câu 3. Thứ tự kiểm tra trong parse_hour

Bước 1. Dùng hai chỉ số để bỏ qua khoảng trắng hai đầu.
Bước 2. Kiểm tra phần còn lại có đúng 5 ký tự.
Bước 3. Kiểm tra ký tự thứ ba là dấu hai chấm.
Bước 4. Kiểm tra bốn ký tự còn lại đều là chữ số từ 0 đến 9.
Bước 5. Dùng int() để chuyển hai chữ số giờ và hai chữ số phút. Kiểm tra giờ từ 0 đến 23 và phút từ 0 đến 59. Nếu qua mọi bước thì trả về giờ. Nếu trượt một bước thì trả về None.

Kiểm tra độ dài trước giúp truy cập vị trí dấu hai chấm an toàn và loại "9:05" dù int("9") đọc được. Kiểm tra dấu hai chấm giúp loại "12-30" dù hai phần số đều chuyển được. Kiểm tra chữ số trước int() tránh lỗi chuyển kiểu và loại định dạng có dấu cộng hoặc khoảng trắng ở giữa.

Câu 4. Mã giả cho peak_hour_message

counts, invalid_count ← count_by_hour(times)
peak_hour ← 0
Với hour lần lượt từ 1 đến 23:
    Nếu counts[hour] > counts[peak_hour]:
        peak_hour ← hour
Nếu counts[peak_hour] = 0:
    Trả thông báo chưa có đơn hợp lệ kèm invalid_count
Định dạng peak_hour bằng hai chữ số
Trả thông báo khung giờ, counts[peak_hour] và invalid_count

Vòng lặp xét giờ theo thứ tự tăng dần và chỉ đổi giờ cao điểm khi gặp số đếm lớn hơn. Nếu bằng nhau thì giờ đã chọn luôn sớm hơn và được giữ lại.

Câu 5. Độ phức tạp

Hàm | Thời gian theo số dòng n với độ dài mỗi dòng có giới hạn | Bộ nhớ phụ
parse_hour | O(1) cho một dòng | O(1)
count_by_hour | O(n), duyệt danh sách một lần | O(1), 24 ô đếm và một bộ đếm lỗi
peak_hour_message | O(n), gồm đếm và quét thêm 24 ô | O(1)

Nếu độ dài dòng có thể tùy ý, với một dòng dài L, thời gian kiểm tra trong trường hợp xấu nhất là O(L) vì phải bỏ qua khoảng trắng. Với n dòng, thời gian xấu nhất là O(n + tổng độ dài các dòng). Hai chỉ số và các đoạn cắt hai ký tự giữ bộ nhớ phụ O(1) ngay cả khi gặp dòng rất dài.

Cách lưu từng giờ hợp lệ rồi sắp xếp theo thứ tự mất O(n) bộ nhớ phụ. Cách sắp xếp so sánh thông thường mất O(n log n) thời gian trong trường hợp xấu nhất. Dùng 24 ô đếm mất O(n) thời gian theo số dòng có độ dài giới hạn và O(1) bộ nhớ phụ.

Câu 6. Thêm khung giờ vắng nhất

Sau khi đếm, có thể tìm giờ vắng nhất trong lúc quét 24 ô. Bỏ qua ô bằng 0 và giữ giờ có số đơn dương nhỏ nhất. Nếu áp dụng cùng quy tắc chọn giờ sớm hơn khi hòa, chỉ cập nhật khi số đếm nhỏ hơn hẳn. Nếu cả 24 ô bằng 0 thì không có giờ vắng nhất để báo. Phần này chỉ thêm một biến giữ giờ đã chọn và các phép so sánh trên 24 ô, nên thời gian vẫn O(n) và bộ nhớ phụ vẫn O(1).
