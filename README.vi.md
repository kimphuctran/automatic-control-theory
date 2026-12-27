# Lý thuyết điều khiển tự động

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

**Kim Phuc Tran** · [ENSAIT, Université de Lille](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **Bản tiếng Việt dành cho sinh viên (185 trang)** · [Đọc trực tuyến](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Tải PDF](https://github.com/kimphuctran/automatic-control-theory/raw/refs/heads/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)
- **Bản tiếng Anh dành cho sinh viên (177 trang)** · [Đọc trực tuyến](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf) · [Tải PDF](https://github.com/kimphuctran/automatic-control-theory/raw/refs/heads/master/textbook/Automatic_Control_Theory_Student.pdf)

[Mở phòng thực hành](https://kimphuctran.github.io/automatic-control-theory/?lang=vi) · [Mô phỏng ổn định](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=vi) · [Tải bộ thực hành](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Dự đoán kết quả, chạy thí nghiệm rồi thay đổi một giả thiết. Trong báo cáo, phân biệt chứng minh, kiểm tra bằng số và quan sát thực nghiệm.

## Lịch sử giảng dạy, biên soạn và biên tập

Học phần này thuộc chương trình giảng dạy mà tôi từng bước xây dựng từ năm 2009 đến hết tháng 8 năm 2018. Sau khi dạy lý thuyết điều khiển và tự động hóa công nghiệp ở Việt Nam, tôi dạy Python và học máy tại Université Bretagne Sud. Tháng 9 năm 2018, tôi bắt đầu công tác tại ENSAIT. [Quá trình giảng dạy, mục 1.2.1 (PDF)](https://lilloa.univ-lille.fr/bitstream/handle/20.500.12210/74884/HDR_TRAN_Kim-Phuc.pdf#page=22)

**2009 · Biên soạn bài giảng**

Năm 2009, khi là giảng viên Trường Đại học Phan Châu Trinh tại Quảng Nam, tôi biên soạn bài giảng đầu tiên cho học phần *Lý thuyết điều khiển tự động*.

**2009–2012 · Giảng dạy**

Tôi giảng dạy học phần này từ năm 2009 đến hết năm 2012. Một câu hỏi của lý thuyết điều khiển cổ điển vẫn xuyên suốt giáo trình. Làm thế nào để biết một hệ đang đáp ứng tốt có còn ổn định khi thay đổi hệ số khuếch đại, tải hoặc chu kỳ lấy mẫu?

**2014–2018 · Biên tập và hoàn thiện**

Trong giai đoạn 2014–2018, tôi biên tập và hoàn thiện học liệu cốt lõi của học phần.

**2018–2024 · Từ điều khiển tự động đến tính toán khoa học**

Năm 2018, tôi bắt đầu công tác tại ENSAIT, Đại học Lille. Trong chương trình kỹ sư, sinh viên sử dụng Python và học máy để ra quyết định về sản xuất và tồn kho. Tại Lille, tôi giảng dạy *Machine Learning with Python* cho nghiên cứu sinh của trường đào tạo tiến sĩ MADIS từ năm 2023 và *Using Python for Research* cho nghiên cứu sinh của ENGSYS từ năm 2024.

**Tháng 12/2026 · Hiệu đính lần cuối, cập nhật chọn lọc và công bố**

Tháng 12 năm 2026, tôi rà soát và trau chuốt bản thảo lần cuối, cập nhật một số ví dụ theo tri thức hiện nay và công bố rộng rãi hai bản dành cho sinh viên. Các thí nghiệm Python, ứng dụng AI và chuyên đề nghiên cứu HCLM phản ánh những phát triển sau thời kỳ giảng dạy ban đầu.

Cả hai bản dành cho sinh viên đều gồm 30 chương và 120 bài tập, dùng chung mã Python và 30 sổ tay Jupyter.

## Góc nhìn nghiên cứu

Các chuyên đề nghiên cứu và thí nghiệm Python mới phản ánh công việc sau này của tôi. Phần VI kết nối giới hạn của cơ cấu chấp hành, giám sát quá trình bằng thống kê và điều khiển phi tập trung với Human-Centered Learning Mechanics (HCLM). Tổng số lỗi giảm từ 78 xuống 45 nhưng xuất hiện thêm sáu lỗi khi tầm nhìn bị che khuất. Cần bằng chứng gì để có thể chấp nhận chính sách mới?

**Vòng phản hồi tiếp theo** · [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=162) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=169)

Trong bài viết cuối sách, tôi trình bày mối liên hệ giữa các nghiên cứu ban đầu về sai số đo, biểu đồ kiểm soát và việc thiết kế những bước cập nhật mà kỹ sư có thể kiểm tra, giới hạn hoặc tạm dừng.

Các dự án nghiên cứu  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Quá trình giảng dạy](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Chạy cả 30 thí nghiệm](run_all.py)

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
| 01 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=8) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=8) | **Điều khiển nhiệt độ** · Khi công suất nhiệt thất thoát tăng thêm 4 W, nhiệt độ cân bằng của từng phương án thay đổi bao nhiêu? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=12) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=13) | **Các đường truyền trong vòng kín** · Tín hiệu thử nào giúp phát hiện việc đảo dấu nhiễu đo trong phương trình đầu ra? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=17) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=18) | **Điểm không và độ quá điều chỉnh** · Chuyển điểm không từ −4 sang +4 làm thay đổi chuyển động ban đầu như thế nào? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=21) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=23) | **Quỹ đạo nghiệm số** · Có bao nhiêu cực đi sang nửa mặt phẳng phải khi K tăng từ 5,9 lên 6,1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=26) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=29) | **Nyquist và thời gian trễ** · Độ trễ bao nhiêu sẽ làm hết dự trữ pha tại tần số cắt biên độ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=31) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=34) | **Tích lũy quá mức ở khâu tích phân** · Vì sao bộ PI thông thường vẫn yêu cầu công suất tối đa sau khi giảm giá trị đặt ở giây thứ 12? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=37) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=40) | **Đặt cực** · Độ lớn cực đại của lực thay đổi thế nào khi chuyển các cực từ −3 và −2 sang −6 và −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=41) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=45) | **Lấy mẫu và ổn định** · Vì sao bàn trượt có đáp ứng khác nhau khi chu kỳ lấy mẫu là 0,35 s và 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=46) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=50) | **Ước lượng vận tốc** · Bộ lọc Kalman giảm RMSE của ước lượng vận tốc bao nhiêu so với phương pháp sai phân lùi? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=50) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=55) | **Phân tích Lyapunov cục bộ** · Với bán kính 1,5, từ ma trận P có thể suy ra cận nào cho tốc độ suy giảm của hàm Lyapunov? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=55) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=61) | **Phản hồi tối ưu** · Chi phí nhỏ nhất trên lưới hệ số phản hồi chênh lệch bao nhiêu so với nghiệm Riccati? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=60) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=66) | **Điều khiển dự báo có ràng buộc** · Từ trạng thái ban đầu 3, vì sao cả bốn tín hiệu điều khiển trong phương án tối ưu đầu tiên đều bằng −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=66) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=72) | **Điều khiển nhiệt độ bằng bộ điều khiển số** · Với chu kỳ lấy mẫu 1 s, hệ số khuếch đại nào đưa cực của hệ rời rạc đến −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=71) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=77) | **Lưới tần số** · Độ trễ 0,45 s có vượt ngưỡng trễ tới hạn đầu tiên tính từ dự trữ pha không? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=75) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=81) | **MPC với CVXPY** · Vì sao bài toán dự báo bốn bước có nghiệm khả thi khi xuất phát từ 3 nhưng vô nghiệm khi xuất phát từ 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=80) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=86) | **Nhận dạng hệ thống** · Tăng biên độ kích thích từ 0 lên 0,3 ảnh hưởng thế nào đến hạng của ma trận dữ liệu và sai số trên tập kiểm định? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=84) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=90) | **Phản hồi bằng mạng nơ-ron** · Cực của hệ tuyến tính hóa thay đổi thế nào khi chặn hằng số Lipschitz của số hạng hiệu chỉnh ở mức 0,35? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=88) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=94) | **Lặp chính sách** · Từ hệ số ban đầu 0,3, sau sáu lần cập nhật, hệ số học được chênh lệch bao nhiêu so với hệ số LQR? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=92) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=99) | **Hệ chuyển mạch** · Bán kính phổ của tích ma trận qua hai bước thay đổi thế nào khi phần tử ngoài đường chéo tăng từ 0,4 lên 0,8? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=97) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=104) | **Lọc tín hiệu điều khiển** · Khi độ lớn nhiễu không vượt quá 0,08, hệ số co 0,8 ảnh hưởng thế nào đến độ lớn của trạng thái cuối? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=102) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=109) | **Ma sát tại khớp robot** · Vì sao năng lượng của khớp tăng khi bù ma sát theo mô hình đã học mà không giới hạn hệ số bù? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=107) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=114) | **Điều độ sản xuất** · Chuẩn của sai số thay đổi thế nào khi mỗi chế độ điều độ được duy trì trong ba chu kỳ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=112) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=119) | **Bám quỹ đạo xe** · Khi xe đi được 3 m mỗi chu kỳ lấy mẫu, ảnh trễ một chu kỳ làm thay đổi bán kính phổ như thế nào? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=117) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=124) | **Cân bằng của robot hình người** · Với tầm bước tối đa 0,30 m, vì sao độ lệch ban đầu 0,20 m và 0,21 m dẫn đến hai kết quả khác nhau? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=122) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=129) | **Bổ sung hàng trong chuỗi cung ứng** · Phương sai lượng đặt hàng thay đổi thế nào khi dùng dự báo từ mô hình đã khớp thay cho dự báo bằng không? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=128) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=135) | **Thời hạn sấy vải** · Van phun còn dư công suất có giúp vải đạt độ ẩm yêu cầu sau năm chu kỳ không? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=135) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=142) | **Giám sát hệ kín** · Vì sao nhiệt kế chỉ giống nhau trong khi nhiệt độ thực của hai mẫu chênh nhau một kelvin? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=142) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=149) | **Điều khiển phi tập trung** · Vì sao trạm đầu lại đưa phôi xa đích hơn để giúp trạm kế tiếp? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=149) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=156) | **HCLM và ổn định vòng kín** · Vì sao sai số học giảm trong khi các cực của hệ có trễ lại tiến gần biên ổn định? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Automatic_Control_Theory_Student.pdf#page=155) · [VI](https://cdn.jsdelivr.net/gh/kimphuctran/automatic-control-theory@master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=162) | **Bằng chứng để tăng quyền tự chủ** · Có nên chấp nhận mức giảm từ 78 xuống 45 lỗi nếu có thêm sáu lỗi khi tầm nhìn bị che khuất? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
