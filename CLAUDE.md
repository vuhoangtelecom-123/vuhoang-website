# Website bán hàng Vũ Hoàng Telecom

- Chủ dự án: Vũ Mạnh Quân, Tổng giám đốc Vũ Hoàng Telecom. Trao đổi bằng tiếng Việt.
- Trang hiện tại của công ty: vuhoangtelecom.vn (được dùng nội dung, ảnh). Ảnh sản phẩm khác chỉ lấy từ trang chính thức của hãng, tuyệt đối không lấy trang trôi nổi. Không ghi tên hay link trang bán hàng khác trên website và trong kho này. t0, t4 (ASUS), t5 (H3C), t6 (Canon), t1 (Lenovo), t7 (Epson) đã có ảnh chính hãng; t2 (HP), t3 (Acer) đang dùng hình minh họa, chờ ảnh từ hãng.
- Yêu cầu: tông đỏ chủ đạo, so sánh giá dễ, phóng to/thu nhỏ ảnh, icon hotline nhân viên, Zalo, địa chỉ 3 miền kèm Google Maps, trợ lý AI tư vấn khách. Bài tin tức viết mới, không chép.
- Chi nhánh: Hà Nội (chị Nga, 0913 803 803), Nha Trang (Hiếu, 0915 810 810, thay cho Đà Nẵng), TP. Hồ Chí Minh (Mr. Quân, 0903 682 222).

Trang tĩnh, không cần build. `index.html`: giao diện, thông tin liên hệ (SHOP, BRANCH, STAFF). `data.js`: sản phẩm và tin. `img/`: ảnh.
Đặt hàng: trang soạn nội dung đơn, khách tự dán và gửi vào Zalo OA của công ty (không có máy chủ).
Phí lắp đặt (FEE) theo bảng giá Vũ Hoàng Service từ 01/09/2023, cần anh Quân duyệt lại. Gợi ý mua kèm: MORE.
Chưa làm: trả góp, chi nhánh còn hàng, trợ lý AI thật. Anh Quân sẽ dựng máy chủ sau, khi đó hướng dẫn từng bước rồi thay hàm reply() bằng lệnh gọi máy chủ (khóa API chỉ nằm trên máy chủ). Tự cập nhật giá cũng chưa làm.
Đếm người truy cập: hằng GA trong index.html, đang trống, chờ anh Quân tạo Google Analytics và gửi mã G-.
Kho hàng: `kho.js` (6.602 sản phẩm vuhoangtelecom.vn lấy ngày 27/12/2026, tạo tự động, tải sau khi trang mở) và `mota/*.json` (mô tả, chia theo mã % 64). Ảnh kho lấy trực tiếp từ vuhoangtelecom.vn, nên trang đó phải còn hoạt động. `data.js` là 35 sản phẩm nổi bật, hiện trước. Giá 0 hiện "Liên hệ báo giá". Danh mục: hằng MENU. Tập lệnh tạo kho: `tools/build_kho.py`.
