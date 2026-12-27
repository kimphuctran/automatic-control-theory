# Circuit Theory · Lý thuyết mạch

Kim Phuc Tran. Bilingual author’s monograph edition, December 2026.

## Build both books

Install a full TeX Live distribution with XeLaTeX, BibTeX and MakeIndex, plus the Liberation Serif, Sans and Mono fonts. From the directory containing the folders `src` and `figures`, run:

    sh src/build.sh

The PDFs are written to `pdf/Circuit_Theory_EN.pdf` and `pdf/Ly_thuyet_mach_VI.pdf`. The two independent entry points are `src/Circuit_Theory_EN.tex` and `src/Ly_thuyet_mach_VI.tex`. Edit the corresponding numbered chapter under `src/en/` or `src/vi/`. Both editions use the shared file `src/book-common.tex` for typography and `src/references.bib` for citations. Keep the directory structure when unpacking.

The included unmodified Springer Nature files are `SNmono.cls` v6.00 (11 November 2025), `spbasic.bst` and `svind.ist`. These template files retain their original attribution. The title page identifies the author’s teaching edition. Scientific diagrams are supplied as vector PDFs. The book has native chapter and section numbering, cross-references, chapter abstracts, keywords, a bibliography and a subject index.

[Springer Nature’s monograph template](https://www.overleaf.com/latex/templates/template-for-springer-nature-monographs/jkmjvjrkqrpb) · [Course website](https://kimphuctran.github.io/automatic-control-theory/circuit-theory/)

## Biên dịch và biên tập

Cài TeX Live đầy đủ, XeLaTeX, BibTeX, MakeIndex và bộ phông Liberation. Giữ nguyên hai thư mục `src` và `figures`, sau đó chạy lệnh ở trên. Mỗi bản có tệp chính riêng, các chương nằm trong `src/vi/` hoặc `src/en/`. Sửa tài liệu tham khảo trong `src/references.bib`. Lệnh biên dịch tạo cả hai PDF, cập nhật mục lục, tham chiếu và chỉ mục.

Ba tệp mẫu của Springer Nature được giữ nguyên. Trang tên sách ghi rõ đây là ấn bản giảng dạy của tác giả. Các ví dụ kiểm chứng trong phòng thực hành chạy bằng Python 3.10 trở lên từ bộ học liệu đầy đủ.
