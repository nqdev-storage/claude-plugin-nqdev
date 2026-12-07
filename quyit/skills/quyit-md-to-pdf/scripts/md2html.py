#!/usr/bin/env python3
"""Markdown (tập con) -> HTML có CSS nhúng, stdlib. Chạy: python -I md2html.py in.md out.html"""
import html
import re
import sys
from pathlib import Path

# [nqdev] Ngắt trang chỉ bằng CSS vì Chromium in PDF theo CSS; không cần công cụ ngoài.
CSS = """
@page { size: A4; margin: 16mm 14mm }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1f2328 }
h1, h2, h3, h4 { break-after: avoid; break-inside: avoid; line-height: 1.25 }
h1 { font-size: 20pt; border-bottom: 2px solid #d0d7de; padding-bottom: 4px }
h2 { font-size: 15pt } h3 { font-size: 12.5pt } h4 { font-size: 11pt }
p, li { orphans: 3; widows: 3 }
.lead { break-after: avoid }
.lead + ul, .lead + ol { break-before: avoid }
tr, pre, blockquote, .shot, figure, li { break-inside: avoid }
table { border-collapse: collapse; width: 100%; margin: 8px 0 }
th, td { border: 1px solid #d0d7de; padding: 4px 8px; text-align: left; vertical-align: top }
th { background: #f0f3f6 }
pre { white-space: pre-wrap; word-break: break-word; border: 1px solid #d0d7de; background: #f6f8fa; padding: 8px; font-size: 9.5pt }
code { font-family: Consolas, 'Courier New', monospace; background: #f0f3f6; padding: 0 3px }
pre code { background: none; padding: 0 }
blockquote { margin: 8px 0; padding: 4px 12px; border: 1px solid #d0d7de; border-left: 4px solid #8c959f; background: #f6f8fa }
.shot { border: 2px dashed #8c959f; background: #fafbfc; padding: 12px; margin: 10px 0; text-align: center; color: #57606a }
figure { margin: 10px 0; text-align: center } img { max-width: 100% }
hr { border: 0; border-top: 1px solid #d0d7de; margin: 14px 0 }
"""

SHOT_RE = re.compile(r"<!--\s*SCREENSHOT:\s*(.*?)\s*(?:\|\s*Gợi ý:\s*(.*?))?\s*-->", re.S)
IMG_RE = re.compile(r"^\s*!\[([^\]]*)\]\(([^)\s]+)[^)]*\)\s*$")
LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
HEAD_RE = re.compile(r"^(#{1,4})\s+(.*?)\s*#*\s*$")
HR_RE = re.compile(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$")
SHOT_MARK = "@@SHOT@@"

e = html.escape


def inline(text):
    codes = []
    def keep(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)
    text = re.sub(r"`([^`]+)`", keep, text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = e(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: "<code>%s</code>" % e(codes[int(m.group(1))], quote=False), text)
    return text


def is_lead(raw):
    s = raw.strip()
    return s.endswith(":") or s.endswith(":**") or re.fullmatch(r"\*\*[^*]+\*\*", s) is not None


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells, cur, in_code = [], "", False
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\" and line[i + 1:i + 2] == "|":
            cur += "|"; i += 2; continue
        if c == "`":
            in_code = not in_code
        if c == "|" and not in_code:
            cells.append(cur.strip()); cur = ""
        else:
            cur += c
        i += 1
    cells.append(cur.strip())
    return cells


def render_list(items, pos, base):
    tag = "ol" if items[pos][1] else "ul"
    out = ["<%s>" % tag]
    while pos < len(items) and items[pos][0] >= base:
        ind, _, text = items[pos]
        pos += 1
        li = inline(text)
        if pos < len(items) and items[pos][0] > ind:
            sub, pos = render_list(items, pos, items[pos][0])
            li += sub
        out.append("<li>%s</li>" % li)
    out.append("</%s>" % tag)
    return "".join(out), pos


def shot_box(desc, hint, caption):
    parts = ["[Ảnh cần chụp] " + e(desc, quote=False)]
    if caption:
        parts.append("<em>%s</em>" % e(caption, quote=False))
    if hint:
        parts.append("Gợi ý: " + e(hint, quote=False))
    return '<div class="shot">%s</div>' % "<br>".join(parts)


def image_block(alt, path, base_dir):
    p = Path(path)
    p = p if p.is_absolute() else base_dir / p
    if p.is_file():
        return '<figure><img src="%s" alt="%s"><figcaption>%s</figcaption></figure>' % (
            p.resolve().as_uri(), e(alt), e(alt, quote=False))
    return shot_box("Không tìm thấy ảnh: " + path, "", alt)


def blocks(lines, base_dir):
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        if ln.lstrip().startswith(SHOT_MARK):
            desc, hint = ln.strip()[len(SHOT_MARK):].split("@@", 1)
            i += 1
            j = i
            while j < n and not lines[j].strip():
                j += 1
            caption = ""
            if j < n and IMG_RE.match(lines[j]):
                caption = IMG_RE.match(lines[j]).group(1); i = j + 1
            out.append(shot_box(desc, hint, caption)); continue
        if ln.lstrip().startswith("```"):
            i += 1; code = []
            while i < n and not lines[i].lstrip().startswith("```"):
                code.append(lines[i]); i += 1
            i += 1
            out.append("<pre><code>%s</code></pre>" % e("\n".join(code), quote=False)); continue
        m = HEAD_RE.match(ln)
        if m:
            lv = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (lv, inline(m.group(2)), lv)); i += 1; continue
        if HR_RE.match(ln):
            out.append("<hr>"); i += 1; continue
        if "|" in ln and i + 1 < n and SEP_RE.match(lines[i + 1]) and "|" in lines[i + 1]:
            head = split_row(ln); i += 2; rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_row(lines[i])); i += 1
            t = "<table><thead><tr>%s</tr></thead><tbody>" % "".join("<th>%s</th>" % inline(c) for c in head)
            for r in rows:
                r = (r + [""] * len(head))[:len(head)]
                t += "<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r)
            out.append(t + "</tbody></table>"); continue
        if ln.lstrip().startswith(">"):
            q = []
            while i < n and lines[i].lstrip().startswith(">"):
                q.append(re.sub(r"^\s*>\s?", "", lines[i])); i += 1
            out.append("<blockquote>%s</blockquote>" % blocks(q, base_dir)); continue
        m = IMG_RE.match(ln)
        if m:
            out.append(image_block(m.group(1), m.group(2), base_dir)); i += 1; continue
        if LIST_RE.match(ln):
            items = []
            while i < n and lines[i].strip():
                lm = LIST_RE.match(lines[i])
                if lm:
                    items.append((len(lm.group(1).replace("\t", "    ")), lm.group(2)[0].isdigit(), lm.group(3)))
                elif lines[i][:1] in " \t" and items:
                    ind, o, t = items[-1]; items[-1] = (ind, o, t + " " + lines[i].strip())
                else:
                    break
                i += 1
            pos = 0
            while pos < len(items):
                h, pos = render_list(items, pos, items[pos][0]); out.append(h)
            continue
        para = []
        while i < n and lines[i].strip() and not (HEAD_RE.match(lines[i]) or HR_RE.match(lines[i])
              or lines[i].lstrip().startswith(("```", ">", SHOT_MARK)) or LIST_RE.match(lines[i])):
            para.append(lines[i].strip()); i += 1
        raw = " ".join(para)
        out.append('<p%s>%s</p>' % (' class="lead"' if is_lead(raw) else "", inline(raw)))
    return "\n".join(out)


def convert(text, base_dir):
    text = SHOT_RE.sub(lambda m: "\n%s%s@@%s\n" % (SHOT_MARK, " ".join(m.group(1).split()), " ".join((m.group(2) or "").split())), text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    body = blocks(text.replace("\r\n", "\n").split("\n"), base_dir)
    return '<!DOCTYPE html>\n<html lang="vi"><head><meta charset="utf-8"><style>%s</style></head><body>\n%s\n</body></html>' % (CSS, body)


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python -I md2html.py <in.md> <out.html>")
    src = Path(sys.argv[1])
    Path(sys.argv[2]).write_text(convert(src.read_text(encoding="utf-8"), src.resolve().parent), encoding="utf-8")


if __name__ == "__main__":
    main()
