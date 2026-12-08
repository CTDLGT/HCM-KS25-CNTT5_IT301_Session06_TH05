# Bài 5 · Sao kê MB Bank

Bản tham khảo có hỗ trợ AI để ôn tập. Đề yêu cầu bản nộp ở mức AI-0.

## Đầu vào, đầu ra và luồng

| Chức năng | Đầu vào | Kết quả và trường hợp biên |
|---|---|---|
| Xem sao kê | k nguyên dương | In tối đa k dòng, mới nhất trước, tiền có dấu. k lớn thì in tất cả, lịch sử rỗng không in giao dịch. |
| Ghi giao dịch | Nội dung và tiền nguyên khác 0 | Thêm vào cuối với mã MB tăng dần. Nội dung trống hoặc tiền sai báo lỗi, lịch sử giữ nguyên. |
| Quan sát dung lượng | n nguyên từ 1 đến 100 | In mốc ban đầu và những lần `sys.getsizeof` thay đổi. n sai được báo lỗi. |
| Đo hai cách dựng sao kê | Ba kích cỡ lịch sử mô phỏng | In thời gian bản cũ và mới bằng mili giây. Mỗi kích cỡ dùng cùng bộ dữ liệu cho cả hai hàm. |
| Thoát | Lựa chọn 5 | In lời chào. Lựa chọn sai in hướng dẫn rồi cho nhập lại. |

Menu tạo dữ liệu mẫu một lần, kiểm tra tham số, gọi hàm nghiệp vụ rồi hiển thị. `latest_first` đọc từ chỉ số cuối lùi dần và thêm tham chiếu vào kết quả, vì vậy list lịch sử giữ nguyên. Số giao dịch thực tế trả về là `m = min(k, len(txs))` với k hợp lệ.

## Chi phí dựng sao kê

Lần chèn đầu tiên của `statement_slow` dịch 0 tham chiếu, lần thứ hai dịch 1, đến cuối dịch n − 1. Tổng là n(n − 1)/2, thời gian O(n²), bộ nhớ kết quả O(n). Đọc từ cuối và `append` tốn O(m) thời gian trung bình và O(m) bộ nhớ kết quả. Khi lấy toàn bộ, m bằng n.

### Đo trên Python 3.12.9

Bảng lấy trung vị của năm lần chạy `benchmark((n,), number=1)` cho mỗi kích cỡ. Dựng dữ liệu trước khi bấm giờ.

| Số giao dịch | Chèn đầu (ms) | Đọc từ cuối (ms) | Chèn đầu tăng | Đọc từ cuối tăng |
|---:|---:|---:|---:|---:|
| 20.000 | 38,8943 | 0,4879 | — | — |
| 40.000 | 302,1026 | 2,6901 | 7,77× | 5,51× |
| 80.000 | 1.454,3019 | 9,7130 | 4,81× | 3,61× |

Đây là tỷ lệ quan sát được trong lần đo này. Big-O biểu diễn số thao tác theo kích cỡ, còn tỷ lệ thời gian thực có thể thay đổi theo tải máy và chi phí cấp phát bộ nhớ.

## Mốc dung lượng với 40 lần thêm

| Số phần tử | getsizeof (byte) | Tăng (byte) |
|---:|---:|---:|
| 0 | 56 | — |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

Từ 34 đến 40 phần tử vẫn đo được 376 byte. Số đo tính kích thước của list trên Python đang chạy, gồm vùng chứa tham chiếu. Vì list thường cấp dư chỗ, phần lớn lần `append` chỉ ghi vào ô có sẵn. Tổng chi phí của n lần thêm là O(n), nên chi phí trung bình phân bổ mỗi lần là O(1).

## Kết quả kiểm thử

| Dữ liệu hoặc thao tác | Mong đợi | Chạy thực tế |
|---|---|---|
| k = 3 với dữ liệu mẫu | MB005, MB004, MB003 | MB005, MB004, MB003 |
| k = 10 với năm giao dịch, và k = 3 với lịch sử rỗng | Năm dòng và danh sách rỗng | Đúng cả hai |
| Ghi Trà sữa với -45000, rồi thử nội dung trống và tiền 0 | Ghi MB006, in -45.000đ, báo đúng hai lỗi | Đạt theo bộ kiểm tra CLI |
| Quan sát 40 lần thêm | Mốc trùng với việc gọi trực tiếp `sys.getsizeof` | Đạt, các mốc như bảng trên |
| Lấy đủ 300.000 giao dịch | Từ MB300000 đến MB000001, dưới 1 giây | Đúng toàn bộ thứ tự, 0,0253 giây |

Chạy `python -B kiem_tra.py` trong thư mục bài, đạt **6/6 mục**, gồm kịch bản `main.py` tự động và kiểm tra thời gian.
