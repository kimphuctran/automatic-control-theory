# Circuit Theory · Lý thuyết mạch

Kim Phuc Tran · Phan Chau Trinh University · Expanded bilingual author’s edition, December 2026

[Read the English book](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/) · [Đọc sách bằng tiếng Việt](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/vi/) · [Bilingual Springer Nature LaTeX source](src/Circuit_Theory_Springer_LaTeX.zip)

| Materials / Học liệu | English | Tiếng Việt |
| --- | --- | --- |
| Book / Giáo trình | [PDF · 70 pages](pdf/Circuit_Theory_EN.pdf) | [PDF · 70 trang](pdf/Ly_thuyet_mach_VI.pdf) |
| Classroom presentation / Slide giảng dạy | [PowerPoint · 29 slides](slides/Circuit_Theory_EN.pptx) | [PowerPoint · 29 slide](slides/Ly_thuyet_mach_VI.pptx) |
| Chapter 14 bridge lab / Thực hành mạch cầu | [Open in Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/circuit-theory/lab/Bridge_Record29_EN.ipynb) · [Notebook](lab/Bridge_Record29_EN.ipynb) | [Mở trong Colab](https://colab.research.google.com/github/kimphuctran/automatic-control-theory/blob/master/circuit-theory/lab/Mach_cau_Ban_ghi_29_VI.ipynb) · [Notebook](lab/Mach_cau_Ban_ghi_29_VI.ipynb) |
| Interactive RC experiment / Thực hành RC | [Run both measurement designs](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/lab/?lang=en) | [So sánh hai thiết kế phép đo](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/lab/?lang=vi) |

## From a measured voltage to a decision

Which measurement would change an engineer’s decision? Part I develops balance equations, meter loading and two-terminal equivalents. Part II connects transient and sinusoidal observations to circuit parameters. Part III examines XAI work from 2014–2018, then identifies which RC parameters a waveform can support. Part IV traces the author’s early instrumentation work to research on measurement error, a five-resistor bridge manuscript with Kim Duc Tran, and a proposed prospective evaluation motivated by Human-Centered Learning Mechanics. Fifteen chapters share worked examples, 42 solved problems, reproducible experiments, a glossary, references and an index.

Trang lịch sử nối đề tài cảm biến hồng ngoại và mạch vi điện tử tại Đại học Phan Châu Trinh (2010–2011), bài báo về sai số đo công bố trực tuyến năm 2016, và nghiên cứu mạng điện trở năm 2026. Chương 14 tính lại các cận cho mạch cầu từ năm số đọc gốc. Chương 15 thiết kế một đánh giá tiến cứu về việc chấp thuận quy tắc mới. Các cỡ mẫu ở chương này là kết quả tính toán phục vụ thiết kế.

[Bridge manuscript and public data](https://github.com/kimphuctran/resistive-network-certificates) · [Measurement-error paper](https://doi.org/10.1002/qre.2087) · [HCLM preprint, version 4](https://arxiv.org/abs/2605.22940v4)

## Worked circuits / Ví dụ tính từng bước

Each of the 15 chapters has a new labeled circuit, four worked steps and an independently solvable variation. In chapter 4 students check charge conservation as two capacitors exchange energy. In chapter 7 they derive the transfer function of a two-stage unbuffered RC filter. In chapter 14 they assemble the reduced conductance matrix for the healthy bridge and check the nominal service resistance of 0.945102 Ω before reconstructing three diagnostic results.

Mỗi chương có thêm một sơ đồ mạch, bốn bước tính và một bài tự luyện có lời giải. Ví dụ ở Chương 4 dùng bảo toàn điện tích khi nối hai tụ điện. Chương 7 giải thích vì sao hai tầng lọc RC ảnh hưởng lẫn nhau. Ở Chương 14, sinh viên lập ma trận điện dẫn nút, tính điện trở vận hành danh định 0,945102 Ω rồi đối chiếu kết quả từ ba bộ đầu dò. Trên điện thoại có thể phóng to từng sơ đồ ở phần ví dụ mới.

Run the Chapter 14 notebook from top to bottom. It retrieves the pinned nominal conductances, seed-41 measurements and reference rows, and can also use its embedded verified case. Compare the 100 mS shunt against the strict one-sided 2.5% service limit, then test 75 mS and a resistor with manufacturing tolerance. Predictions and archived observations are identified in the notebook.

Chạy tất cả các ô để đọc năm số đo từ bản ghi mô phỏng số 29 và giải lại các phương trình Kirchhoff. Với nhánh mắc thêm 100 mS, hai bộ ba đầu dò cho mức **tăng** lớn nhất 4,9564% và 1,7197%. Tiếp theo, đổi điện dẫn hoặc dung sai điện trở và giải thích vì sao quyết định có thể đổi.

## Reproduce the experiments / Tái lập thực nghiệm

Run from the course directory with Python 3.10+ and its standard library. Từ thư mục học phần, chạy các lệnh sau bằng Python 3.10 trở lên.

    python3 lab/rc_diagnosis.py --csv results.csv
    python3 lab/bridge_record29.py

The RC audit reproduces 81 component decisions from 120 synthetic circuits, with 80 agreements among the 81 decisions. The bridge audit performs a fresh nodal solve and compares nine values with archived results. For two probe triples the simulated 100 mS shunt has worst service-resistance changes of 4.9564% and 1.7197%, respectively. The course browser also permits a second RC run with a known added resistance. [Archived RC data](lab/results.csv) · [Bridge audit source](lab/bridge_record29.py)

## Typeset the monograph / Biên dịch chuyên khảo

The English and Vietnamese books use the official Springer Nature authored-monograph class SNmono v6.00. The source bundle contains the unmodified class and publisher styles, both manuscripts, vector figures and build instructions. With full TeX Live and Liberation fonts installed, run the following command from the course directory.

    sh src/build.sh

Bộ nguồn dùng chung phông, khổ sách 170 × 244 mm và các kiểu của mẫu chuyên khảo. Mỗi ngôn ngữ có tệp chính và từng chương có thể chỉnh sửa riêng. [Build instructions / Hướng dẫn](src/README.md) · [Official template](https://www.overleaf.com/latex/templates/template-for-springer-nature-monographs/jkmjvjrkqrpb)
