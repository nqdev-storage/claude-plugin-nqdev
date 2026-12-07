#!/usr/bin/env python3
"""In dòng đầu/cuối từng trang PDF và báo đề mục/câu dẫn đứng cuối trang. Cần PyMuPDF (tùy chọn).
Chạy: PYTHONIOENCODING=utf-8 python check_pages.py file.pdf"""
import statistics
import sys

# [nqdev] `python -I` bỏ qua PYTHONIOENCODING nên ép UTF-8 ngay trong script.
sys.stdout.reconfigure(encoding="utf-8")
try:
    import pymupdf as fitz  # PyMuPDF
except ImportError:
    sys.exit("Thiếu PyMuPDF (fitz). Không tự cài: hỏi người dùng, được đồng ý thì cài trong venv ở thư mục tạm.")


def page_lines(page):
    """Trả về [(text, font_size)] theo thứ tự đọc, bỏ dòng rỗng."""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            spans = [s for s in ln["spans"] if s["text"].strip()]
            if spans:
                out.append(("".join(s["text"] for s in spans).strip(), max(s["size"] for s in spans)))
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python check_pages.py <file.pdf>")
    doc = fitz.open(sys.argv[1])
    pages = [page_lines(p) for p in doc]
    sizes = [sz for pl in pages for _, sz in pl]
    body = statistics.median(sizes) if sizes else 0
    problems = 0
    print("Số trang:", len(pages))
    for i, pl in enumerate(pages, 1):
        if not pl:
            print("Trang %d: (trống)" % i); continue
        print("Trang %d\n  đầu : %s\n  cuối: %s" % (i, pl[0][0][:90], pl[-1][0][:90]))
        text, size = pl[-1]
        # Đề mục lớn hơn chữ thường; câu dẫn kết thúc bằng ':'. Trang cuối thì không có khối kế tiếp.
        if i < len(pages) and (size > body * 1.15 or text.endswith(":")):
            problems += 1
            print("  CẢNH BÁO: đề mục/câu dẫn đứng cuối trang, nội dung ngay sau ở trang %d" % (i + 1))
    print("Lỗi ngắt trang phát hiện:", problems)


if __name__ == "__main__":
    main()
