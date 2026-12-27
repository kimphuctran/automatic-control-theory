# Circuit Theory · Lý thuyết mạch

Kim Phuc Tran · Phan Chau Trinh University · Author’s teaching edition, December 2026

[Read in English](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/) · [Đọc bằng tiếng Việt](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/vi/)

| Materials / Học liệu | English | Tiếng Việt |
| --- | --- | --- |
| Lecture notes / Bài giảng (21 pages) | [PDF](pdf/Circuit_Theory_EN.pdf) | [PDF](pdf/Ly_thuyet_mach_VI.pdf) |
| Classroom presentation / Slide giảng dạy (19 slides) | [PowerPoint](slides/Circuit_Theory_EN.pptx) | [PowerPoint](slides/Ly_thuyet_mach_VI.pptx) |
| Interactive RC experiment / Thực hành RC | [Open](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/lab/?lang=en) | [Mở](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/lab/?lang=vi) |
| Editable manuscript / Bản thảo | [XeLaTeX](src/Circuit_Theory_EN.tex) | [XeLaTeX](src/Ly_thuyet_mach_VI.tex) |

The twelve lessons cover Kirchhoff’s laws, nodal and mesh analysis, network equivalents, first- and second-order circuits, AC power and filters, then explainable diagnosis. Historical readings span 2014–2018. The 2026 edition adds an RC laboratory and a research case from Kim Duc Tran and Kim Phuc Tran’s manuscript *Test Selection and Decision Certificates for Resistive Networks With Ambiguous Faults*. [Bridge experiment and archived measurements](https://github.com/kimphuctran/resistive-network-certificates)

Học phần bắt nguồn từ việc giảng dạy Lý thuyết mạch của Kim Phuc Tran tại Đại học Phan Châu Trinh. Phần lịch sử ghi lại đề tài cảm biến hồng ngoại và mạch vi điện tử năm 2010–2011. Hai bản cùng có 12 bài, bài tập kèm lời giải và ví dụ về quyết định kiểm tra một mạch cầu khi chưa biết duy nhất điện trở hỏng.

## Reproduce the RC experiment / Tái lập bài thực hành RC

From the course directory, run Python 3.10+ using only its standard library. Từ thư mục học phần, chạy Python 3.10 trở lên, dùng thư viện chuẩn.

```sh
python3 lab/rc_diagnosis.py --csv results.csv
```

[Archived CSV, 120 synthetic units](lab/results.csv). The ideal browser experiment illustrates identifiability. The Python experiment adds noise and tests the review rule.

## Typeset the books / Biên dịch giáo trình

Install XeLaTeX and Liberation Serif. Obtain SNmono.cls v6.00 from the [Springer Nature monograph template](https://www.overleaf.com/latex/templates/template-for-springer-nature-monographs/jkmjvjrkqrpb) and put the class on the TeX search path or in the course root. From the course root, compile each file twice to resolve page references. Cài phông Liberation Serif và lớp SNmono. Từ thư mục gốc của học phần, biên dịch mỗi tệp hai lần để cập nhật liên kết trang.

```sh
xelatex -halt-on-error src/Circuit_Theory_EN.tex
xelatex -halt-on-error src/Circuit_Theory_EN.tex
xelatex -halt-on-error src/Ly_thuyet_mach_VI.tex
xelatex -halt-on-error src/Ly_thuyet_mach_VI.tex
```
