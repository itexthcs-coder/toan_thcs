# QUY TẮC TẠO DẠNG TOÁN TỰ ĐỘNG (DỰ ÁN TOAN_THCS)

## I. YÊU CẦU KỸ THUẬT BẮT BUỘC (TUYỆT ĐỐI KHÔNG VI PHẠM)

1. **Cấu trúc code:**
   - Giữ nguyên cấu trúc format và khối `import` của file mẫu.
   - Tên file `dang[X]_p[Y]_[mã_bài].py` phải khớp tuyệt đối với tên hàm `def bt_dang[X]_p[Y]_[mã_bài](self):`.
   - Các trường `noidungcauhoi` và `loigiai` bắt buộc sử dụng định dạng `%s` (tuyệt đối không dùng f-string cho hai biến này).
   - Không thay đổi logic khung chương trình nếu không cần thiết.
   - Random các số trong bài toán để tạo ra nhiều câu hỏi khác nhau, đảm bảo tính toán chính xác và số liệu hợp lý.

2. **Định dạng chuỗi:**
   - Tuyệt đối không sử dụng raw string (không dùng tiền tố `r` trước dấu nháy).
   - Tất cả các số, biến số, công thức liên quan đến toán học bắt buộc đặt trong `$...$`.

3. **Quy tắc LaTeX:**
   - Trong `$...$`: Không dùng ký hiệu `||` cho quan hệ song song, thay bằng `//`.
   - Không ghi chú thích nguồn sách/đề thi trong đề bài và lời giải.

4. **Số & Làm tròn:**
   - Số thập phân bắt buộc dùng dấu phẩy `,` (ví dụ: `2.5` → `2,5`).
   - Nếu bài toán yêu cầu làm tròn kết quả, bắt buộc dùng `from decimal import Decimal, ROUND_HALF_UP`.

5. **Xuống dòng & Ký tự escape (vì không dùng raw string):**
   - Dùng `\\\\` khi cần xuống dòng trong LaTeX.
   - Các lệnh LaTeX khác chỉ dùng hai dấu gạch chéo `\\` trong chuỗi Python (ví dụ: `\\True`, `\\cdot`, `\\dfrac`, `\\sqrt`, `\\widehat`, `\\Delta`...).

6. **Phương án trả lời (`p1`, `p2`):**
   - Không thêm dấu chấm `.` ở cuối các phương án A, B, C, D (trong `\choice`) hoặc a, b, c, d (trong `\choiceTFn`).
   - Phần 1 (`p1`): Dùng `\choice` với 4 ngoặc nhọn `{...}`, phương án đúng có tiền tố `\True `, xáo trộn ngẫu nhiên bằng `random.shuffle()`.
   - Phần 2 (`p2`): Dùng `\choiceTFn` với 4 ngoặc nhọn `{...}`, bắt buộc đảm bảo `1 <= count_true_answers <= 3`.
   - Phần 3 (`p3`): Dùng `\shortans[0]{$đáp_án$}`.
   - Phần 4 (`p4`): Tự luận thuần túy, không dùng `\choice`, `\choiceTFn` hay `\shortans`.

7. **Lời giải:**
   - Viết chi tiết, đầy đủ, không viết tắt.
   - Trình bày rõ ràng từng bước lập luận và tính toán như trong nội dung gốc (nếu có ảnh hoặc tài liệu mẫu).

8. **Hình vẽ (nếu có):**
   - Vẽ bằng TikZ nhúng trực tiếp vào `noidungcauhoi` (không dùng `\includegraphics`).
   - Giữ đúng hình dạng 100% như ảnh cung cấp, màu `black`, **không random tọa độ điểm**.
   - Độ dày nét vẽ: `line width=1pt` (nét đứt thêm `dashed`), điểm: `\fill (X) circle (1pt) node[...] {$X$};`.
   - Tuân thủ đúng phong cách code TikZ sau:
     ```latex
     \\begin{center}
     \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
     \\coordinate (A) at (0,0);
     \\coordinate (B) at (6,0);
     \\draw[line width=1pt] (A)--(B);
     \\draw[line width=1pt, dashed] (A)--(C);
     \\fill (A) circle (1pt) node[left] {$A$};
     \\end{tikzpicture}
     \\end{center}
     ```

## II. QUY TRÌNH TỰ ĐỘNG HÓA DỮ LIỆU & KIỂM THỬ

1. **Cập nhật `data_dang_toan.py`:**
   - Kiểm tra danh sách `dang_p[Y]_[mã_bài]` trong `data_dang_toan.py` (tạo mới nếu chưa có) để lấy số thứ tự `X` tiếp theo.
   - Chèn tuple `(X, "[Mã_định_danh] Kỹ năng/Ứng dụng: Tên dạng toán ngắn gọn")` vào cuối danh sách.
   - Quy ước `[Mã_định_danh]`: `[Khối][D/H][Chương][Bài][A/B/C/D tương ứng p1/p2/p3/p4][N/T/V][XX]`.

2. **Kiểm tra & Biên dịch PDF:**
   - Chạy thử bằng Python nhiều lần để kiểm tra lỗi cú pháp, lỗi thoát chuỗi `\`, lỗi chia cho 0 và đối chiếu đáp án.
   - Biên dịch thử đoạn LaTeX sinh ra sang file PDF; nếu có bất kỳ lỗi biên dịch nào, tự động sửa file `.py` cho đến khi xuất PDF thành công.
   - Chạy lệnh `python tao_manifest.py` để cập nhật mã băm vào `manifest.json`.