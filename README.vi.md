# Lý thuyết điều khiển tự động

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

[**Kim Phuc Tran**](https://sites.google.com/view/kim-phuc-tran)  
*Automatic Control Theory. From feedback fundamentals to AI-enabled systems* · 2026

- **Bản tiếng Việt dành cho sinh viên (259 trang)** · [Đọc trực tuyến](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf) · [Tải PDF](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf)
- **Bản tiếng Anh dành cho sinh viên (251 trang)** · [Đọc trực tuyến](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf) · [Tải PDF](https://raw.githubusercontent.com/kimphuctran/automatic-control-theory/master/textbook/Automatic_Control_Theory_Student.pdf)

[Mở phòng thực hành](https://kimphuctran.github.io/automatic-control-theory/?lang=vi) · [Mô phỏng ổn định](https://kimphuctran.github.io/automatic-control-theory/stability.html?lang=vi) · [Tải bộ thực hành](https://kimphuctran.github.io/automatic-control-theory/Python_Labs.zip)

Dự đoán kết quả, chạy thí nghiệm rồi thay đổi một giả thiết. Trong báo cáo, phân biệt chứng minh, kiểm tra bằng số và quan sát thực nghiệm.

**Lý thuyết mạch · Chuyên khảo 2026** · [Sách tiếng Việt](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/vi/) · [English](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/) · [Thực hành RC](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/lab/?lang=vi) · [Nguồn LaTeX Việt–Anh](circuit-theory/src/Circuit_Theory_Springer_LaTeX.zip) · [Nghiên cứu và học liệu](circuit-theory/) · [Thực hành mạch cầu Chương 14 (Colab)](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/circuit-theory/lab/Mach_cau_Ban_ghi_29_VI.ipynb)

## Điều khiển robot · 21 / 24

Mở rộng bài 21 và 24. Thay đổi chu kỳ lấy mẫu, tải và giới hạn mômen của cánh tay gắp đặt. Sau đó kiểm tra khả năng lấy lại thăng bằng của robot hình người khi mỗi bước kéo dài thêm 10 ms. So sánh cực cục bộ với mô phỏng có bão hòa và tìm biên miền hút.

[**Robot công nghiệp**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=vi&case=arm) · [**Thăng bằng robot hình người**](https://kimphuctran.github.io/automatic-control-theory/robotics/?lang=vi&case=humanoid)  
Bài giảng · [PDF EN](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_EN.pdf) · [PDF VI](https://kimphuctran.github.io/automatic-control-theory/robotics/Control_VI.pdf) · [Python](robotics/robot_control.py) · [Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/robotics/Robot_Control.ipynb) · [Jupyter](robotics/Robot_Control.ipynb)

## Lịch sử giảng dạy, biên soạn và biên tập

Từ năm 2009 đến năm 2018, tôi giảng dạy các học phần sau tại Trường Đại học Phan Châu Trinh (PCT) và Trường Đại học Đông Á (UDA).

- Toán kỹ thuật
- Lý thuyết mạch
- Lý thuyết điều khiển tự động
- Thiết bị điều khiển tự động trong công nghiệp
- Xử lý tín hiệu số và ứng dụng trong viễn thông (bao gồm Lý thuyết thông tin)

**2009 · Biên soạn bài giảng**

Năm 2009, tôi biên soạn những bài giảng đầu tiên cho học phần *Lý thuyết điều khiển tự động*.

**2009–2012 · Giảng dạy**

Tôi giảng dạy học phần này từ năm 2009 đến hết năm 2012. Một câu hỏi của lý thuyết điều khiển cổ điển vẫn xuyên suốt giáo trình. Làm thế nào để biết một hệ đang đáp ứng tốt có còn ổn định khi thay đổi hệ số khuếch đại, tải hoặc chu kỳ lấy mẫu?

**2014–2018 · Biên tập và hoàn thiện**

Từ năm 2014 đến tháng 8 năm 2018, tôi biên tập và hoàn thiện học liệu cốt lõi của học phần.

**Tháng 12/2026 · Hiệu đính lần cuối, cập nhật chọn lọc và công bố**

Tháng 12 năm 2026, tôi hiệu đính bản thảo, cập nhật một số ví dụ và công bố hai bản giáo trình tiếng Anh và tiếng Việt dành cho sinh viên.

Cả hai bản dành cho sinh viên đều gồm 40 chương và 160 bài tập, dùng chung mã Python và 40 sổ tay Jupyter.

Tôi phát triển phần kiến thức nền tảng từ năm 2009 đến tháng 8 năm 2018 và công bố sau một số hiệu đính nhỏ. Các chương mới mở rộng học phần với bài toán thiết kế và thí nghiệm số.

**31–35 · Điều khiển số và thiết kế bộ điều khiển dự báo**  
Biến đổi Z và bộ nhớ · Đặt cực bằng RST · PID số và lượng tử hóa · Từ phương sai tối thiểu đến MPC · MPC đa biến khử sai lệch tĩnh

**36–40 · Điều khiển mờ, điều khiển trượt và tính bền vững**  
Điều khiển mờ Mamdani · Ổn định của hệ Takagi–Sugeno · Điều khiển trượt · Trượt rời rạc và super-twisting · MPC dạng ống và sai số bị chặn

[Cực và độ trễ](https://kimphuctran.github.io/automatic-control-theory/digital.html?lang=vi)


## Góc nhìn nghiên cứu

Các chuyên đề nghiên cứu và thí nghiệm Python mới phản ánh công việc sau này của tôi. Phần VI kết nối giới hạn của cơ cấu chấp hành, giám sát quá trình bằng thống kê và điều khiển phi tập trung với Human-Centered Learning Mechanics (HCLM). Tổng số lỗi giảm từ 78 xuống 45 nhưng xuất hiện thêm sáu lỗi khi tầm nhìn bị che khuất. Cần bằng chứng gì để có thể chấp nhận chính sách mới?

**Vòng phản hồi tiếp theo** · [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=234) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=241)

Trong bài viết cuối sách, tôi trình bày mối liên hệ giữa các nghiên cứu ban đầu về sai số đo, biểu đồ kiểm soát và việc thiết kế những bước cập nhật mà kỹ sư có thể kiểm tra, giới hạn hoặc tạm dừng.

Các dự án nghiên cứu  
[HCLM](https://github.com/kimphuctran/HCLM-CAN-WE-TRUST-THE-NEXT-AI-UPDATE) · [Directional MPC](https://github.com/kimphuctran/directional-mpc) · [Digital actuation](https://github.com/kimphuctran/exact-digital-actuation-budgets) · [SPM](https://github.com/kimphuctran/budgeted-post-run-review) · [Witsenhausen](https://github.com/kimphuctran/witsenhausen-projected-proximal) · [TEX-KNOW](https://github.com/kimphuctran/TEX-KNOW) · [MIPST-KNOW](https://github.com/kimphuctran/MIPST-KNOW) · [Autonomy Frontier](https://github.com/kimphuctran/autonomy-frontier-theorem)

[Quá trình giảng dạy](https://sites.google.com/view/kim-phuc-tran#h.4tq8yq7n190f) · [Chạy cả 40 thí nghiệm](run_all.py)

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
| 01 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=10) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=10) | **Điều khiển nhiệt độ** · Khi công suất nhiệt thất thoát tăng thêm 4 W, nhiệt độ cân bằng của từng phương án thay đổi bao nhiêu? | [Python](labs/lab01.py) | [Jupyter](notebooks/notebook01.ipynb) |
| 02 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=14) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=14) | **Các đường truyền trong vòng kín** · Tín hiệu thử nào giúp phát hiện việc đảo dấu nhiễu đo trong phương trình đầu ra? | [Python](labs/lab02.py) | [Jupyter](notebooks/notebook02.ipynb) |
| 03 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=19) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=19) | **Điểm không và độ quá điều chỉnh** · Chuyển điểm không từ −4 sang +4 làm thay đổi chuyển động ban đầu như thế nào? | [Python](labs/lab03.py) | [Jupyter](notebooks/notebook03.ipynb) |
| 04 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=23) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=24) | **Quỹ đạo nghiệm số** · Có bao nhiêu cực đi sang nửa mặt phẳng phải khi K tăng từ 5,9 lên 6,1? | [Python](labs/lab04.py) | [Jupyter](notebooks/notebook04.ipynb) |
| 05 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=28) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=30) | **Nyquist và thời gian trễ** · Độ trễ bao nhiêu sẽ làm hết dự trữ pha tại tần số cắt biên độ? | [Python](labs/lab05.py) | [Jupyter](notebooks/notebook05.ipynb) |
| 06 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=33) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=35) | **Tích lũy quá mức ở khâu tích phân** · Vì sao bộ PI thông thường vẫn yêu cầu công suất tối đa sau khi giảm giá trị đặt ở giây thứ 12? | [Python](labs/lab06.py) | [Jupyter](notebooks/notebook06.ipynb) |
| 07 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=39) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=41) | **Đặt cực** · Độ lớn cực đại của lực thay đổi thế nào khi chuyển các cực từ −3 và −2 sang −6 và −4? | [Python](labs/lab07.py) | [Jupyter](notebooks/notebook07.ipynb) |
| 08 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=43) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=46) | **Lấy mẫu và ổn định** · Vì sao bàn trượt có đáp ứng khác nhau khi chu kỳ lấy mẫu là 0,35 s và 0,45 s? | [Python](labs/lab08.py) | [Jupyter](notebooks/notebook08.ipynb) |
| 09 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=48) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=51) | **Ước lượng vận tốc** · Bộ lọc Kalman giảm RMSE của ước lượng vận tốc bao nhiêu so với phương pháp sai phân lùi? | [Python](labs/lab09.py) | [Jupyter](notebooks/notebook09.ipynb) |
| 10 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=53) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=56) | **Phân tích Lyapunov cục bộ** · Với bán kính 1,5, từ ma trận P có thể suy ra cận nào cho tốc độ suy giảm của hàm Lyapunov? | [Python](labs/lab10.py) | [Jupyter](notebooks/notebook10.ipynb) |
| 11 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=58) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=62) | **Phản hồi tối ưu** · Chi phí nhỏ nhất trên lưới hệ số phản hồi chênh lệch bao nhiêu so với nghiệm Riccati? | [Python](labs/lab11.py) | [Jupyter](notebooks/notebook11.ipynb) |
| 12 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=63) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=67) | **Điều khiển dự báo có ràng buộc** · Từ trạng thái ban đầu 3, vì sao cả bốn tín hiệu điều khiển trong phương án tối ưu đầu tiên đều bằng −1? | [Python](labs/lab12.py) | [Jupyter](notebooks/notebook12.ipynb) |
| 13 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=69) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=74) | **Điều khiển nhiệt độ bằng bộ điều khiển số** · Với chu kỳ lấy mẫu 1 s, hệ số khuếch đại nào đưa cực của hệ rời rạc đến −1? | [Python](labs/lab13.py) | [Jupyter](notebooks/notebook13.ipynb) |
| 14 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=74) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=79) | **Lưới tần số** · Độ trễ 0,45 s có vượt ngưỡng trễ tới hạn đầu tiên tính từ dự trữ pha không? | [Python](labs/lab14.py) | [Jupyter](notebooks/notebook14.ipynb) |
| 15 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=78) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=83) | **MPC với CVXPY** · Vì sao bài toán dự báo bốn bước có nghiệm khả thi khi xuất phát từ 3 nhưng vô nghiệm khi xuất phát từ 3,5? | [Python](labs/lab15.py) | [Jupyter](notebooks/notebook15.ipynb) |
| 16 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=83) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=88) | **Nhận dạng hệ thống** · Tăng biên độ kích thích từ 0 lên 0,3 ảnh hưởng thế nào đến hạng của ma trận dữ liệu và sai số trên tập kiểm định? | [Python](labs/lab16.py) | [Jupyter](notebooks/notebook16.ipynb) |
| 17 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=87) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=92) | **Phản hồi bằng mạng nơ-ron** · Cực của hệ tuyến tính hóa thay đổi thế nào khi chặn hằng số Lipschitz của số hạng hiệu chỉnh ở mức 0,35? | [Python](labs/lab17.py) | [Jupyter](notebooks/notebook17.ipynb) |
| 18 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=91) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=96) | **Lặp chính sách** · Từ hệ số ban đầu 0,3, sau sáu lần cập nhật, hệ số học được chênh lệch bao nhiêu so với hệ số LQR? | [Python](labs/lab18.py) | [Jupyter](notebooks/notebook18.ipynb) |
| 19 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=95) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=101) | **Hệ chuyển mạch** · Bán kính phổ của tích ma trận qua hai bước thay đổi thế nào khi phần tử ngoài đường chéo tăng từ 0,4 lên 0,8? | [Python](labs/lab19.py) | [Jupyter](notebooks/notebook19.ipynb) |
| 20 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=100) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=106) | **Lọc tín hiệu điều khiển** · Khi độ lớn nhiễu không vượt quá 0,08, hệ số co 0,8 ảnh hưởng thế nào đến độ lớn của trạng thái cuối? | [Python](labs/lab20.py) | [Jupyter](notebooks/notebook20.ipynb) |
| 21 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=105) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=111) | **Ma sát tại khớp robot** · Vì sao năng lượng của khớp tăng khi bù ma sát theo mô hình đã học mà không giới hạn hệ số bù? | [Python](labs/lab21.py) | [Jupyter](notebooks/notebook21.ipynb) |
| 22 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=110) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=116) | **Điều độ sản xuất** · Chuẩn của sai số thay đổi thế nào khi mỗi chế độ điều độ được duy trì trong ba chu kỳ? | [Python](labs/lab22.py) | [Jupyter](notebooks/notebook22.ipynb) |
| 23 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=115) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=121) | **Bám quỹ đạo xe** · Khi xe đi được 3 m mỗi chu kỳ lấy mẫu, ảnh trễ một chu kỳ làm thay đổi bán kính phổ như thế nào? | [Python](labs/lab23.py) | [Jupyter](notebooks/notebook23.ipynb) |
| 24 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=120) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=126) | **Cân bằng của robot hình người** · Với tầm bước tối đa 0,30 m, vì sao độ lệch ban đầu 0,20 m và 0,21 m dẫn đến hai kết quả khác nhau? | [Python](labs/lab24.py) | [Jupyter](notebooks/notebook24.ipynb) |
| 25 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=125) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=131) | **Bổ sung hàng trong chuỗi cung ứng** · Phương sai lượng đặt hàng thay đổi thế nào khi dùng dự báo từ mô hình đã khớp thay cho dự báo bằng không? | [Python](labs/lab25.py) | [Jupyter](notebooks/notebook25.ipynb) |
| 26 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=131) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=137) | **Thời hạn sấy vải** · Van phun còn dư công suất có giúp vải đạt độ ẩm yêu cầu sau năm chu kỳ không? | [Python](labs/lab26.py) | [Jupyter](notebooks/notebook26.ipynb) |
| 27 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=138) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=144) | **Giám sát hệ kín** · Vì sao nhiệt kế chỉ giống nhau trong khi nhiệt độ thực của hai mẫu chênh nhau một kelvin? | [Python](labs/lab27.py) | [Jupyter](notebooks/notebook27.ipynb) |
| 28 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=145) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=151) | **Điều khiển phi tập trung** · Vì sao trạm đầu lại đưa phôi xa đích hơn để giúp trạm kế tiếp? | [Python](labs/lab28.py) | [Jupyter](notebooks/notebook28.ipynb) |
| 29 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=152) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=158) | **HCLM và ổn định vòng kín** · Vì sao sai số học giảm trong khi các cực của hệ có trễ lại tiến gần biên ổn định? | [Python](labs/lab29.py) | [Jupyter](notebooks/notebook29.ipynb) |
| 30 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=158) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=164) | **Bằng chứng để tăng quyền tự chủ** · Có nên chấp nhận mức giảm từ 78 xuống 45 lỗi nếu có thêm sáu lỗi khi tầm nhìn bị che khuất? | [Python](labs/lab30.py) | [Jupyter](notebooks/notebook30.ipynb) |
| 31 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=165) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=172) | **Biến đổi Z và bộ nhớ** · Vì sao số đo sau lọc có thể đạt đỉnh sau khi xung đã kết thúc một mẫu? | [Python](labs/lab31.py) | [Jupyter](notebooks/notebook31.ipynb) |
| 32 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=173) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=180) | **Đặt cực bằng RST** · Các cực đã chọn thay đổi thế nào khi bộ xử lý gây trễ thêm một mẫu? | [Python](labs/lab32.py) | [Jupyter](notebooks/notebook32.ipynb) |
| 33 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=181) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=188) | **PID số và lượng tử hóa** · Tại sao đầu ra dừng ở 0,40 dù bộ truyền động cho phép mức 0,45? | [Python](labs/lab33.py) | [Jupyter](notebooks/notebook33.ipynb) |
| 34 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=187) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=194) | **Từ phương sai tối thiểu đến MPC** · Giới hạn mức thay đổi lệnh ảnh hưởng ra sao đến hai quyết định đầu tiên? | [Python](labs/lab34.py) | [Jupyter](notebooks/notebook34.ipynb) |
| 35 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=194) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=201) | **MPC đa biến khử sai lệch tĩnh** · Làm sao khử sai lệch tĩnh khi hai vòng điều khiển dùng chung cơ cấu chấp hành? | [Python](labs/lab35.py) | [Jupyter](notebooks/notebook35.ipynb) |
| 36 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=201) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=208) | **Điều khiển mờ Mamdani** · Vùng chồng lấn của các luật và cách giải mờ ảnh hưởng thế nào đến lệnh gần điểm cân bằng? | [Python](labs/lab36.py) | [Jupyter](notebooks/notebook36.ipynb) |
| 37 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=208) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=215) | **Ổn định của hệ Takagi–Sugeno** · Khi nội suy hai luật phản hồi, phép thử Lyapunov chung cần xét những số hạng chéo nào? | [Python](labs/lab37.py) | [Jupyter](notebooks/notebook37.ipynb) |
| 38 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=214) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=221) | **Điều khiển trượt** · Cần chặn nhiễu nào để bảo đảm bàn định vị tiến đến mặt trượt? | [Python](labs/lab38.py) | [Jupyter](notebooks/notebook38.ipynb) |
| 39 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=221) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=228) | **Trượt rời rạc và super-twisting** · Khi giữ nguyên lệnh giữa hai mẫu, kết luận nào của mô hình liên tục còn đúng? | [Python](labs/lab39.py) | [Jupyter](notebooks/notebook39.ipynb) |
| 40 | [EN](https://kimphuctran.github.io/automatic-control-theory/textbook/Automatic_Control_Theory_Student.pdf#page=228) · [VI](https://kimphuctran.github.io/automatic-control-theory/textbook/Ly_thuyet_dieu_khien_tu_dong.pdf#page=235) | **MPC dạng ống và sai số bị chặn** · So sánh PI, điều khiển mờ, điều khiển trượt và MPC dạng ống trên cùng bộ truyền động 41 mức. Ràng buộc nào có thể chứng minh được? | [Python](labs/lab40.py) | [Jupyter](notebooks/notebook40.ipynb) |
