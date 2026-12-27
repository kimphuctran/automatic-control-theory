#!/bin/sh
# Compile independently from any working directory using a full TeX Live install.
# Biên dịch từ bất kỳ thư mục nào với TeX Live đầy đủ.
set -eu
source_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
build_dir=$(mktemp -d)
trap 'rm -rf "$build_dir"' EXIT HUP INT TERM
mkdir -p "$source_dir/../pdf"
export BIBINPUTS="$source_dir:${BIBINPUTS:-}"
export BSTINPUTS="$source_dir:${BSTINPUTS:-}"
for book in Circuit_Theory_EN Ly_thuyet_mach_VI
do
    cd "$source_dir"
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" "$book.tex"
    (cd "$build_dir" && bibtex "$book" && makeindex -s "$source_dir/svind.ist" "$book.idx")
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" "$book.tex"
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" "$book.tex"
    cp "$build_dir/$book.pdf" "$source_dir/../pdf/.$book.pdf"
    mv "$source_dir/../pdf/.$book.pdf" "$source_dir/../pdf/$book.pdf"
done
