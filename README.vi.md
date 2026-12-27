# Lý thuyết điều khiển tự động

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

**[Tiếng Việt · PDF · 141 trang](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)** · **[Tiếng Anh · PDF · 133 trang](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf)**

[Mở phòng thực hành](https://kimphuctran.github.io/automatic-control-theory/?lang=vi) · [Mô phỏng ổn định](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=vi) · [Tải bộ thực hành](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Dự đoán kết quả, chạy thí nghiệm rồi thay đổi một giả thiết. Trong báo cáo, phân biệt chứng minh, kiểm tra bằng số và quan sát thực nghiệm.

## Lịch sử giảng dạy, biên soạn và biên tập

Học phần này thuộc chương trình giảng dạy mà tôi từng bước xây dựng từ năm 2009 đến hết tháng 8 năm 2018. Sau khi dạy lý thuyết điều khiển và tự động hóa công nghiệp ở Việt Nam, tôi dạy Python và học máy tại Université Bretagne Sud. Tháng 9 năm 2018, tôi bắt đầu công tác tại ENSAIT. [Quá trình giảng dạy, mục 1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

**2009 · Biên soạn bài giảng**

Năm 2009, khi là giảng viên Trường Đại học Phan Châu Trinh tại Quảng Nam, tôi biên soạn bài giảng đầu tiên cho học phần *Lý thuyết điều khiển tự động*.

**2009–2012 · Giảng dạy**

Tôi giảng dạy học phần này từ năm 2009 đến hết năm 2012. Một câu hỏi của lý thuyết điều khiển cổ điển vẫn xuyên suốt giáo trình. Làm thế nào để biết một hệ đang đáp ứng tốt có còn ổn định khi thay đổi hệ số khuếch đại, tải hoặc chu kỳ lấy mẫu?

**2018–2024 · Từ điều khiển tự động đến tính toán khoa học**

Năm 2018, tôi bắt đầu công tác tại ENSAIT, Đại học Lille. Trong chương trình kỹ sư, sinh viên sử dụng Python và học máy để ra quyết định về sản xuất và tồn kho. Tại Lille, tôi giảng dạy *Machine Learning with Python* cho nghiên cứu sinh của trường đào tạo tiến sĩ MADIS từ năm 2023 và *Using Python for Research* cho nghiên cứu sinh của ENGSYS từ năm 2024.

**Tháng 12/2026 · Biên tập và mở rộng giáo trình tiếng Anh**

Bản tiếng Anh phát triển học phần thành 25 chương, bổ sung điều khiển tối ưu, điều khiển có ràng buộc, thực hành Python, học máy và học tăng cường. Sinh viên áp dụng các tiêu chuẩn ổn định cho từng luật điều khiển mới. Năm chương cuối nghiên cứu robot công nghiệp, nhà máy thông minh, xe tự hành, bài toán giữ thăng bằng của robot hình người và chuỗi cung ứng.

Quá trình biên tập thống nhất ký hiệu, ví dụ tính toán và bài tập giữa các chương. Mỗi chương có một chương trình Python và một Jupyter notebook. Hướng dẫn thực hành có bốn ngôn ngữ gồm tiếng Anh, tiếng Pháp, tiếng Hà Lan và tiếng Việt.

Bản tiếng Việt năm 2026 gồm đủ 25 chương và 100 bài tập, với phần diễn giải và đồ thị bằng tiếng Việt. Hai bản dùng chung các chương trình Python.

[Quá trình giảng dạy](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Kết quả kiểm thử 25 chương trình](https://github.com/kimphuctran/automatic-control-theory/actions/runs/51967839929)

## Thí nghiệm với Python

Dùng Python 3.12. Giải nén và mở cửa sổ dòng lệnh trong thư mục chứa tệp requirements.txt. Tạo và kích hoạt môi trường ảo rồi chạy các lệnh sau.

~~~sh
python -m pip install -r requirements.txt
python labs/lab01.py
python run_all.py
~~~

Mỗi chương trình lưu một hình PDF trong thư mục figures. Để mở notebook, dùng hai lệnh cuối để cài và chạy JupyterLab trong cùng môi trường. Các bài dùng dữ liệu mô phỏng và không kết nối với cơ cấu chấp hành thực.

~~~sh
python -m pip install jupyterlab
python -m jupyterlab
~~~

| # | PDF | Câu hỏi | Mã nguồn | Notebook |
|---|---|---|---|---|
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=8) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=8) | **Điều khiển nhiệt độ** · Khi công suất nhiệt thất thoát tăng thêm 4 W, nhiệt độ cân bằng của từng phương án thay đổi bao nhiêu? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=12) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=13) | **Các đường truyền trong vòng kín** · Tín hiệu thử nào giúp phát hiện việc đảo dấu nhiễu đo trong phương trình đầu ra? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=17) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=18) | **Điểm không và độ quá điều chỉnh** · Chuyển điểm không từ −4 sang +4 làm thay đổi chuyển động ban đầu như thế nào? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=21) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=23) | **Quỹ đạo nghiệm số** · Có bao nhiêu cực đi sang nửa mặt phẳng phải khi K tăng từ 5,9 lên 6,1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=25) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=28) | **Nyquist và thời gian trễ** · Độ trễ bao nhiêu sẽ làm hết dự trữ pha tại tần số cắt biên độ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=30) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=33) | **Tích lũy quá mức ở khâu tích phân** · Vì sao bộ PI thông thường vẫn yêu cầu công suất tối đa sau khi giảm giá trị đặt ở giây thứ 12? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=36) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=39) | **Đặt cực** · Độ lớn cực đại của lực thay đổi thế nào khi chuyển các cực từ −3 và −2 sang −6 và −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=40) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=44) | **Lấy mẫu và ổn định** · Vì sao bàn trượt có đáp ứng khác nhau khi chu kỳ lấy mẫu là 0,35 s và 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=44) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=49) | **Ước lượng vận tốc** · Bộ lọc Kalman giảm RMSE của ước lượng vận tốc bao nhiêu so với phương pháp sai phân lùi? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=54) | **Phân tích Lyapunov cục bộ** · Với bán kính 1,5, từ ma trận P có thể suy ra cận nào cho tốc độ suy giảm của hàm Lyapunov? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=59) | **Phản hồi tối ưu** · Chi phí nhỏ nhất trên lưới hệ số phản hồi chênh lệch bao nhiêu so với nghiệm Riccati? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=64) | **Điều khiển dự báo có ràng buộc** · Từ trạng thái ban đầu 3, vì sao cả bốn tín hiệu điều khiển trong phương án tối ưu đầu tiên đều bằng −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=70) | **Điều khiển nhiệt độ bằng bộ điều khiển số** · Với chu kỳ lấy mẫu 1 s, hệ số khuếch đại nào đưa cực của hệ rời rạc đến −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=68) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=75) | **Lưới tần số** · Độ trễ 0,45 s có vượt ngưỡng trễ tới hạn đầu tiên tính từ dự trữ pha không? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=72) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **MPC với CVXPY** · Vì sao bài toán dự báo bốn bước có nghiệm khả thi khi xuất phát từ 3 nhưng vô nghiệm khi xuất phát từ 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=77) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=84) | **Nhận dạng hệ thống** · Tăng biên độ kích thích từ 0 lên 0,3 ảnh hưởng thế nào đến hạng của ma trận dữ liệu và sai số trên tập kiểm định? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=81) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **Phản hồi bằng mạng nơ-ron** · Cực của hệ tuyến tính hóa thay đổi thế nào khi chặn hằng số Lipschitz của số hạng hiệu chỉnh ở mức 0,35? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=85) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Lặp chính sách** · Từ hệ số ban đầu 0,3, sau sáu lần cập nhật, hệ số học được chênh lệch bao nhiêu so với hệ số LQR? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=89) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=97) | **Hệ chuyển mạch** · Bán kính phổ của tích ma trận qua hai bước thay đổi thế nào khi phần tử ngoài đường chéo tăng từ 0,4 lên 0,8? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=93) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Lọc tín hiệu điều khiển** · Khi độ lớn nhiễu không vượt quá 0,08, hệ số co 0,8 ảnh hưởng thế nào đến độ lớn của trạng thái cuối? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=98) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Ma sát tại khớp robot** · Vì sao năng lượng của khớp tăng khi bù ma sát theo mô hình đã học mà không giới hạn hệ số bù? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=103) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Điều độ sản xuất** · Chuẩn của sai số thay đổi thế nào khi mỗi chế độ điều độ được duy trì trong ba chu kỳ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=108) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Bám quỹ đạo xe** · Khi xe đi được 3 m mỗi chu kỳ lấy mẫu, ảnh trễ một chu kỳ làm thay đổi bán kính phổ như thế nào? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=113) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Cân bằng của robot hình người** · Với tầm bước tối đa 0,30 m, vì sao độ lệch ban đầu 0,20 m và 0,21 m dẫn đến hai kết quả khác nhau? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=118) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Bổ sung hàng trong chuỗi cung ứng** · Phương sai lượng đặt hàng thay đổi thế nào khi dùng dự báo từ mô hình đã khớp thay cho dự báo bằng không? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
