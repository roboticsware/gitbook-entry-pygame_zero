#!/usr/bin/env python3
"""
GitBook to PDF Converter (Pygame Zero & Entry Basic)
=====================================================
Convert GitBook markdown projects directly to a single, beautifully formatted
PDF book in one shot.

Features:
- Parses SUMMARY.md for exact chapter ordering and table of contents
- Dot-leader page numbers in Table of Contents (target-counter)
- High-resolution front cover support (A4 image cover or gradient typographic cover)
- Transforms GitBook-specific tags ({% hint %}, {% tabs %}, {% code %}, {% embed %}, <figure>)
- SVG vector icons for callout boxes and code analysis icons (no missing font glyphs)
- Custom badge for :1234: and 🔢 code analysis annotations
- Automatic resolution of local images (.gitbook/assets/...)
- Markdown parsing inside HTML containers (md_in_html)
- Syntax-highlighted code blocks with line numbers (Pygments)
- Elegant book layout: Cover Page, Table of Contents, Headers/Footers with page numbers
- PDF hierarchical bookmarks (Outlines) matching chapters
- Beautiful back cover summarizing book features, audience, and credits
"""

import os
import sys
import re
import html
import json
import hashlib
import zlib
import base64
import urllib.request
import shutil
import subprocess
import argparse
import datetime
import markdown
from pygments.formatters import HtmlFormatter
from weasyprint import HTML, CSS
from pypdf import PdfReader

# Base styling for GitBook PDF conversion
BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Noto+Sans:wght@300;400;500;600;700&family=Noto+Sans+KR:wght@300;400;500;600;700&display=swap');

@page {
  size: A4;
  margin: 22mm 18mm 22mm 18mm;
  @top-right {
    content: "__BOOK_TITLE__";
    font-family: 'Noto Sans', 'Noto Sans KR', sans-serif;
    font-size: 8pt;
    color: #94a3b8;
  }
  @bottom-center {
    content: counter(page);
    font-family: 'Noto Sans', 'Noto Sans KR', sans-serif;
    font-size: 8.5pt;
    color: #64748b;
  }
}

@page cover-page-style {
  size: A4;
  margin: 0;
  @top-right { content: none; }
  @bottom-center { content: none; }
}

@page toc-page-style {
  @top-right { content: none; }
  @bottom-center {
    content: counter(page, lower-roman);
    font-family: 'Noto Sans', 'Noto Sans KR', sans-serif;
    font-size: 8.5pt;
    color: #64748b;
  }
}

@page back-cover-style {
  size: A4;
  margin: 0;
  background: linear-gradient(145deg, #090d16 0%, #1e1b4b 60%, #4338ca 100%);
  @top-right { content: none; }
  @bottom-center { content: none; }
}

html, body {
  margin: 0;
  padding: 0;
}

* {
  box-sizing: border-box;
}

body {
  font-family: 'Noto Sans', 'Noto Sans KR', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Apple SD Gothic Neo", "Pretendard", sans-serif;
  font-size: 10pt;
  line-height: 1.75;
  color: #1e293b;
  word-break: normal;
  overflow-wrap: break-word;
}

/* ================= Cover Page (Image & Typographic) ================= */
.cover-image-container {
  page: cover-page-style;
  page-break-before: avoid;
  page-break-after: always;
  width: 210mm;
  height: 297mm;
  margin: 0;
  padding: 0;
  overflow: hidden;
  background-color: #0f172a;
}

.cover-image-container img {
  width: 210mm;
  height: 297mm;
  object-fit: cover;
  display: block;
}

.cover-container {
  page: cover-page-style;
  page-break-before: avoid;
  page-break-after: always;
  height: 297mm;
  padding: 50mm 25mm 30mm 25mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: linear-gradient(145deg, #090d16 0%, #1e1b4b 60%, #4338ca 100%);
  color: #ffffff;
}

.cover-badge {
  display: inline-block;
  background: rgba(99, 102, 241, 0.2);
  border: 1px solid #818cf8;
  color: #a5b4fc;
  padding: 5px 14px;
  border-radius: 20px;
  font-size: 9.5pt;
  font-weight: 600;
  letter-spacing: 0.05em;
  margin-bottom: 25px;
  text-transform: uppercase;
}

.cover-title {
  font-size: 30pt;
  font-weight: 800;
  line-height: 1.25;
  color: #ffffff;
  margin: 0 0 15px 0;
  letter-spacing: -0.02em;
}

.cover-subtitle {
  font-size: 13.5pt;
  font-weight: 400;
  color: #cbd5e1;
  margin: 0 0 40px 0;
  line-height: 1.5;
}

.cover-divider {
  width: 60px;
  height: 4px;
  background: #818cf8;
  border-radius: 2px;
  margin-bottom: auto;
}

.cover-footer {
  border-top: 1px solid rgba(255, 255, 255, 0.15);
  padding-top: 25px;
  font-size: 9.5pt;
  color: #cbd5e1;
  line-height: 1.8;
}

.cover-footer strong {
  color: #f8fafc;
}

/* ================= Table of Contents ================= */
.toc-page {
  page: toc-page-style;
  page-break-before: always;
  page-break-after: always;
  padding-top: 5mm;
}

.toc-heading {
  font-size: 20pt;
  font-weight: 700;
  color: #0f172a;
  border-bottom: 2px solid #e2e8f0;
  padding-bottom: 12px;
  margin-bottom: 25px;
}

.toc-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.toc-item {
  margin-bottom: 7px;
  font-size: 9.5pt;
  line-height: 1.4;
}

.toc-item a {
  text-decoration: none;
  color: #334155;
  display: flex;
  align-items: baseline;
}

.toc-item a::after {
  content: leader('.') " " target-counter(attr(href), page);
  color: #64748b;
  font-weight: 500;
}

.toc-item-level-0 {
  font-weight: 700;
  font-size: 10.5pt;
  margin-top: 14px;
  margin-bottom: 6px;
}

.toc-item-level-0 a {
  color: #0f172a;
}

.toc-item-level-1 {
  padding-left: 18px;
  font-size: 9.5pt;
}

.toc-item-level-2 {
  padding-left: 36px;
  font-size: 9pt;
  color: #475569;
}

/* ================= Typography & Headings ================= */
h1, h2, h3, h4, h5, h6 {
  color: #0f172a;
  font-weight: 700;
  page-break-after: avoid;
  break-after: avoid;
  line-height: 1.35;
}

section.chapter {
  page-break-before: always;
  break-before: page;
}

section.chapter:first-of-type {
  page-break-before: always;
}

h1 {
  font-size: 22pt;
  border-bottom: 2px solid #e2e8f0;
  padding-bottom: 8px;
  margin-top: 0;
  margin-bottom: 22px;
  page-break-before: avoid;
}

h2 {
  font-size: 15pt;
  border-bottom: 1px solid #f1f5f9;
  padding-bottom: 6px;
  margin-top: 30px;
  margin-bottom: 14px;
}

h3 {
  font-size: 12pt;
  margin-top: 24px;
  margin-bottom: 10px;
}

h4 {
  font-size: 10.5pt;
  margin-top: 18px;
  margin-bottom: 8px;
}

p {
  margin-top: 0;
  margin-bottom: 12px;
}

a {
  color: #4f46e5;
  text-decoration: underline;
}

code:not(.highlight pre code):not(pre code) {
  font-family: 'JetBrains Mono', Menlo, Monaco, Consolas, monospace;
  font-size: 8.5pt;
  background-color: #f1f5f9;
  color: #4338ca;
  padding: 1.5px 5px;
  border-radius: 4px;
  border: 1px solid #e2e8f0;
}

/* Syntax highlighted code blocks */
.highlight {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  margin: 1.2em 0;
  padding: 10px 14px;
  font-size: 8.5pt;
  line-height: 1.5;
  page-break-inside: avoid;
  break-inside: avoid;
  overflow-x: auto;
}

.highlight table {
  border: none !important;
  margin: 0 !important;
  padding: 0 !important;
  width: 100% !important;
}

.highlight td {
  border: none !important;
  padding: 0 !important;
}

.highlight td.linenos {
  width: 32px;
  color: #94a3b8;
  border-right: 1px solid #e2e8f0 !important;
  padding-right: 8px !important;
  margin-right: 8px !important;
  user-select: none;
  text-align: right;
}

.highlight td.code {
  padding-left: 10px !important;
}

.highlight pre {
  margin: 0;
  font-family: 'JetBrains Mono', Menlo, Monaco, Consolas, monospace;
  font-size: 8.5pt;
  white-space: pre-wrap;
  word-break: break-all;
}

.highlight pre code,
.highlight td.code pre code,
pre code {
  font-family: inherit !important;
  font-size: inherit !important;
  line-height: inherit !important;
  margin: 0 !important;
  padding: 0 !important;
  border: none !important;
  background: transparent !important;
  color: inherit !important;
}

/* Blockquotes */
blockquote {
  margin: 1.2em 0;
  padding: 10px 18px;
  border-left: 4px solid #818cf8;
  background-color: #f8fafc;
  color: #334155;
  border-radius: 0 6px 6px 0;
  page-break-inside: avoid;
}

blockquote p:last-child {
  margin-bottom: 0;
}

/* Mark tags */
mark {
  background-color: transparent !important;
  padding: 0 !important;
}
mark[style*="color:yellow"] { color: #d97706 !important; }
mark[style*="color:orange"] { color: #ea580c !important; }
mark[style*="color:purple"] { color: #7c3aed !important; }
mark[style*="color:green"] { color: #059669 !important; }

/* GitBook Hints */
table.gb-hint-table {
  width: 100% !important;
  border-collapse: separate !important;
  border-spacing: 0 !important;
  margin: 1.2em 0 !important;
  border-radius: 8px !important;
  overflow: hidden !important;
  page-break-inside: avoid !important;
}

table.gb-hint-table td {
  border: none !important;
  padding: 0 !important;
}

td.gb-hint-icon-cell {
  width: 24px !important;
  vertical-align: top !important;
  padding: 11px 0 11px 14px !important;
}

td.gb-hint-icon-cell svg {
  width: 18px !important;
  height: 18px !important;
  display: block !important;
}

td.gb-hint-content-cell {
  vertical-align: top !important;
  padding: 10px 16px 10px 10px !important;
  font-size: 9.5pt !important;
  line-height: 1.6 !important;
}

td.gb-hint-content-cell p {
  margin: 0 0 6px 0 !important;
}

td.gb-hint-content-cell p:last-child {
  margin-bottom: 0 !important;
}

table.gb-hint-info, table.gb-hint-note {
  background-color: #f0f9ff !important;
  border: 1px solid #bae6fd !important;
  color: #0c4a6e !important;
}

table.gb-hint-warning {
  background-color: #fffbeb !important;
  border: 1px solid #fde68a !important;
  color: #78350f !important;
}

table.gb-hint-danger, table.gb-hint-caution {
  background-color: #fef2f2 !important;
  border: 1px solid #fecaca !important;
  color: #7f1d1d !important;
}

table.gb-hint-success, table.gb-hint-tip {
  background-color: #f0fdf4 !important;
  border: 1px solid #bbf7d0 !important;
  color: #064e3b !important;
}

table.gb-hint-important {
  background-color: #f5f3ff !important;
  border: 1px solid #ddd6fe !important;
  color: #4c1d95 !important;
}

/* GitBook Tabs Container */
.gb-tabs-card {
  margin: 1.3em 0;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  overflow: hidden;
  page-break-inside: avoid;
}

.gb-tab-item {
  border-bottom: 1px solid #e2e8f0;
}

.gb-tab-item:last-child {
  border-bottom: none;
}

.gb-tab-header {
  background: #f1f5f9;
  padding: 8px 14px;
  font-size: 9pt;
  font-weight: 600;
  color: #1e293b;
  display: flex;
  align-items: center;
  gap: 8px;
}

.gb-tab-badge {
  background: #4338ca;
  color: #ffffff;
  padding: 2px 7px;
  border-radius: 4px;
  font-size: 7.5pt;
  text-transform: uppercase;
}

.gb-tab-body {
  padding: 12px 14px;
  background: #ffffff;
}

.gb-tab-body p:last-child {
  margin-bottom: 0;
}

/* Video embed card */
.gb-embed-card {
  margin: 1.2em 0;
  padding: 10px 16px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-left: 4px solid #ef4444;
  border-radius: 6px;
  font-size: 9.5pt;
  display: flex;
  align-items: center;
  gap: 8px;
  page-break-inside: avoid;
}
.gb-embed-label {
  font-weight: 600;
  color: #0f172a;
}
.gb-embed-link {
  color: #2563eb;
  word-break: break-all;
}

/* Figures and Images */
figure {
  margin: 1.4em 0;
  text-align: center;
  page-break-inside: avoid;
}

figure img, p img {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
  border: 1px solid #e2e8f0;
  margin: 4px auto;
  display: block;
}

figcaption {
  margin-top: 6px;
  font-size: 8.5pt;
  color: #64748b;
  text-align: center;
}

figcaption p {
  margin: 0;
}

.gb-code-explain-icon {
  display: inline-block;
  vertical-align: -3px;
  margin-right: 6px;
}

/* ================= Back Cover Page ================= */
.back-cover-image-container {
  page: back-cover-style;
  page-break-before: always;
  page-break-after: avoid;
  width: 210mm;
  height: 297mm;
  margin: 0;
  padding: 0;
  overflow: hidden;
  background-color: #0f172a;
}

.back-cover-image-container img {
  width: 210mm;
  height: 297mm;
  object-fit: cover;
  display: block;
}

.back-cover-container {
  page: back-cover-style;
  page-break-before: always;
  width: 100%;
  min-height: 297mm;
  padding: 35mm 25mm 25mm 25mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: transparent;
  color: #ffffff;
  box-sizing: border-box;
}

.back-badge {
  display: inline-block;
  background: rgba(99, 102, 241, 0.2);
  border: 1px solid #818cf8;
  color: #a5b4fc;
  padding: 5px 14px;
  border-radius: 20px;
  font-size: 9.5pt;
  font-weight: 600;
  letter-spacing: 0.05em;
  margin-bottom: 25px;
  text-transform: uppercase;
}

.back-title {
  font-size: 21pt;
  font-weight: 700;
  line-height: 1.4;
  color: #ffffff;
  margin: 0 0 20px 0;
  letter-spacing: -0.02em;
}

.back-desc {
  font-size: 10pt;
  line-height: 1.7;
  color: #cbd5e1;
  margin-bottom: 22px;
  word-break: normal;
  overflow-wrap: break-word;
}

.back-features {
  display: block;
  margin-bottom: 25px;
}

.feature-item {
  display: block;
  background: rgba(255, 255, 255, 0.05);
  border-left: 3px solid #818cf8;
  padding: 12px 18px;
  border-radius: 0 8px 8px 0;
  margin-bottom: 12px;
  box-sizing: border-box;
}

.feature-item:last-child {
  margin-bottom: 0;
}

.feature-title {
  font-size: 10.5pt;
  font-weight: 600;
  color: #a5b4fc;
  margin-bottom: 4px;
}

.feature-text {
  font-size: 9.5pt;
  color: #cbd5e1;
  line-height: 1.55;
  margin: 0;
  word-break: normal;
  overflow-wrap: break-word;
  white-space: normal;
}

.back-target {
  border-top: 1px dashed rgba(255, 255, 255, 0.2);
  padding-top: 15px;
  font-size: 9.5pt;
  color: #cbd5e1;
  line-height: 1.55;
  word-break: normal;
  overflow-wrap: break-word;
}

.back-footer {
  border-top: 1px solid rgba(255, 255, 255, 0.15);
  padding-top: 20px;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  font-size: 9.5pt;
  color: #cbd5e1;
}

/* ================= Tables ================= */
table:not(.highlighttable):not(.gb-hint-table) {
  width: 100%;
  border-collapse: collapse;
  margin: 1.3em 0;
  font-size: 9pt;
  page-break-inside: avoid;
}

table:not(.highlighttable):not(.gb-hint-table) th, table:not(.highlighttable):not(.gb-hint-table) td {
  border: 1px solid #cbd5e1;
  padding: 7px 10px;
  text-align: left;
  vertical-align: middle;
}

table:not(.highlighttable):not(.gb-hint-table) th {
  background: #f8fafc;
  font-weight: 600;
  color: #0f172a;
  text-align: center;
}

table:not(.highlighttable) td img {
  max-width: 100%;
  max-height: 220px;
  height: auto;
  display: block;
  margin: 0 auto;
}

/* ================= Mermaid Diagrams ================= */
.mermaid-diagram {
  text-align: center;
  margin: 1.8em auto;
  page-break-inside: avoid;
}

.mermaid-diagram img {
  max-width: 95%;
  height: auto;
  display: block;
  margin: 0 auto;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  background: #ffffff;
  padding: 12px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}
"""

SVG_ICONS = {
    "info": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0284c7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>',
    "note": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0284c7" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>',
    "warning": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#f59e0b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
    "danger": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ef4444" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="15" y1="9" x2="9" y2="15"></line><line x1="9" y1="9" x2="15" y2="15"></line></svg>',
    "caution": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ef4444" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="15" y1="9" x2="9" y2="15"></line><line x1="9" y1="9" x2="15" y2="15"></line></svg>',
    "success": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="9 11 12 14 22 4"></polyline></svg>',
    "tip": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21c0 .55.45 1 1 1h4c.55 0 1-.45 1-1v-1H9v1zm3-19C8.14 2 5 5.14 5 9c0 2.38 1.19 4.47 3 5.74V17c0 .55.45 1 1 1h6c.55 0 1-.45 1-1v-2.26c1.81-1.27 3-3.36 3-5.74 0-3.86-3.14-7-7-7zm2.85 11.1l-.85.6V16h-4v-2.3l-.85-.6A4.997 4.997 0 0 1 7 9c0-2.76 2.24-5 5-5s5 2.24 5 5c0 1.63-.8 3.16-2.15 4.1z"/></svg>',
    "important": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8b5cf6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>'
}


def render_mermaid_to_image(mermaid_code, cache_dir):
    """
    Render Mermaid code to a PNG image using mermaid.ink web service with local caching.
    """
    os.makedirs(cache_dir, exist_ok=True)
    code_hash = hashlib.sha256(mermaid_code.strip().encode('utf-8')).hexdigest()
    cache_path = os.path.join(cache_dir, f"{code_hash}.png")

    if os.path.exists(cache_path):
        return f"file://{os.path.abspath(cache_path)}"

    try:
        data = {
            "code": mermaid_code.strip(),
            "mermaid": {"theme": "default"}
        }
        json_str = json.dumps(data)
        compressed = zlib.compress(json_str.encode('utf-8'), level=9)
        b64_encoded = base64.urlsafe_b64encode(compressed).decode('ascii')
        url = f"https://mermaid.ink/img/pako:{b64_encoded}?type=png"

        req = urllib.request.Request(url, headers={'User-Agent': 'GitBook-PDF-Converter/1.0'})
        with urllib.request.urlopen(req, timeout=15) as response, open(cache_path, 'wb') as out_file:
            shutil.copyfileobj(response, out_file)

        return f"file://{os.path.abspath(cache_path)}"
    except Exception as e:
        print(f"Warning: Failed to render mermaid diagram via mermaid.ink: {e}", file=sys.stderr)
        return None


def parse_summary(summary_path, workspace_dir):
    """
    Parse SUMMARY.md to obtain chapter hierarchy and file paths.
    """
    if not os.path.exists(summary_path):
        raise FileNotFoundError(f"SUMMARY.md not found at {summary_path}")

    with open(summary_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    chapters = []
    pattern = re.compile(r"^(\s*)[*-]\s*\[(.*?)\]\((.*?)\)")

    for line in lines:
        match = pattern.match(line)
        if match:
            indent, title, rel_path = match.groups()
            level = len(indent) // 2
            # Skip external or anchor-only links
            if rel_path.startswith("http://") or rel_path.startswith("https://") or rel_path.startswith("#"):
                continue

            full_path = os.path.normpath(os.path.join(workspace_dir, rel_path))
            chapters.append({
                "level": level,
                "title": title.strip(),
                "rel_path": rel_path.strip(),
                "full_path": full_path
            })

    return chapters


def preprocess_gitbook_markdown(md_content, file_dir, workspace_dir):
    """
    Transform GitBook markdown tags into standard HTML components.
    """
    # 0. Convert Mermaid code blocks to rendered PNG images
    cache_dir = os.path.join(workspace_dir, "pub/mermaid_cache")
    def replace_mermaid(match):
        code = match.group(1).strip()
        img_uri = render_mermaid_to_image(code, cache_dir)
        if img_uri:
            return f'\n\n<div class="mermaid-diagram"><img src="{img_uri}" alt="Mermaid Diagram" /></div>\n\n'
        return match.group(0)

    md_content = re.sub(r'```mermaid\s*\n(.*?)\n```', replace_mermaid, md_content, flags=re.DOTALL)

    # 1. Fix HTML entities and escaped markdown characters
    md_content = md_content.replace(r"\<", "&lt;").replace(r"\>", "&gt;")
    md_content = md_content.replace(r"\~", "~")
    md_content = re.sub(r'&#x20;\s{3,}', '&nbsp;&nbsp;&nbsp;&nbsp;', md_content)
    md_content = md_content.replace("&#x20;", " ").replace("&#x26;", "&")

    # 2. Convert HTML <pre class="language-..."> tags to standard fenced code blocks
    def convert_pre_tags_to_fenced(text):
        def repl(m):
            lang = m.group(1) or 'python'
            code = m.group(2)
            clean_code = re.sub(r'</?[a-zA-Z][^>]*>', '', code)
            clean_code = html.unescape(clean_code)
            clean_code = clean_code.replace('&#x3C;', '<').replace('&#x3E;', '>')
            return f"\n\n```{lang}\n{clean_code.strip()}\n```\n\n"

        pattern = r'<pre\s+class="language-([^"]*)"[^>]*><code[^>]*>(.*?)</code></pre>'
        return re.sub(pattern, repl, text, flags=re.DOTALL)

    md_content = convert_pre_tags_to_fenced(md_content)

    # 3. Replace code analysis icons (both 🔢 and :1234:) with styled vector SVG icon
    code_explain_icon = (
        '<svg class="gb-code-explain-icon" width="16" height="16" viewBox="0 0 20 20" fill="none" style="vertical-align: -3px; margin-right: 5px;">'
        '<rect width="20" height="20" rx="4" fill="#4338ca"/>'
        '<path d="M6 7.5L3.5 10L6 12.5M14 7.5L16.5 10L14 12.5M11.5 6L8.5 14" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    )
    md_content = md_content.replace(":1234:", code_explain_icon)
    md_content = re.sub(r'🔢\s*', f'{code_explain_icon} ', md_content)
    md_content = md_content.replace("🙏", "")

    # 4. Strip empty anchor tags like <a href="#id" id="id"></a>
    md_content = re.sub(r'<a\s+[^>]*id="[^"]*"[^>]*>\s*</a>', '', md_content)

    # 5. Convert GitHub Flavored Markdown (GFM) alerts (> [!NOTE], > [!TIP], etc.)
    def convert_gfm_alerts(text):
        lines = text.split('\n')
        output_lines = []
        i = 0
        while i < len(lines):
            line = lines[i]
            alert_match = re.match(r'^>\s*\\?\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\](?:\s*(.*))?$', line, re.IGNORECASE)
            if alert_match:
                raw_type = alert_match.group(1).upper()
                style_map = {
                    'NOTE': 'info',
                    'TIP': 'tip',
                    'IMPORTANT': 'important',
                    'WARNING': 'warning',
                    'CAUTION': 'danger'
                }
                style = style_map.get(raw_type, 'info')
                first_line_rest = alert_match.group(2) or ''

                bq_lines = []
                if first_line_rest.strip():
                    bq_lines.append(first_line_rest)

                i += 1
                while i < len(lines):
                    curr = lines[i]
                    if re.match(r'^>\s*\\?\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]', curr, re.IGNORECASE):
                        break
                    if curr.startswith('>'):
                        content_line = re.sub(r'^>\s?', '', curr)
                        bq_lines.append(content_line)
                        i += 1
                    elif curr.strip() == '':
                        j = i + 1
                        while j < len(lines) and lines[j].strip() == '':
                            j += 1
                        if j < len(lines) and lines[j].startswith('>') and not re.match(r'^>\s*\\?\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]', lines[j], re.IGNORECASE):
                            while i < j:
                                bq_lines.append('')
                                i += 1
                        else:
                            break
                    else:
                        break

                inner_content = '\n'.join(bq_lines).strip()
                output_lines.append(f'{{% hint style="{style}" %}}\n{inner_content}\n{{% endhint %}}\n')
            else:
                output_lines.append(line)
                i += 1
        return '\n'.join(output_lines)

    md_content = convert_gfm_alerts(md_content)

    # 6. Fix fenced code blocks indented inside blockquotes
    def fix_blockquote_fenced_code(text):
        lines = text.split('\n')
        output_lines = []
        i = 0
        while i < len(lines):
            line = lines[i]
            m_fence = re.match(r'^(\s*>+\s*)```', line)
            if m_fence:
                prefix = m_fence.group(1)
                output_lines.append(line)
                i += 1
                while i < len(lines):
                    curr = lines[i]
                    if re.match(r'^\s*>+\s*```\s*$', curr):
                        output_lines.append(curr)
                        i += 1
                        break
                    m_line = re.match(r'^(' + re.escape(prefix) + r'?)(.*)$', curr)
                    if m_line:
                        p = m_line.group(1)
                        c = m_line.group(2)
                        output_lines.append(f"{p}    {c}")
                    else:
                        output_lines.append(curr)
                    i += 1
            else:
                output_lines.append(line)
                i += 1
        return '\n'.join(output_lines)

    md_content = fix_blockquote_fenced_code(md_content)

    inner_md_parser = markdown.Markdown(
        extensions=['fenced_code', 'tables', 'nl2br', 'attr_list', 'md_in_html']
    )

    # 7. GitBook Embed tags ({% embed url="..." %})
    video_svg_icon = (
        '<svg class="gb-video-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" style="vertical-align: -4px; margin-right: 8px;">'
        '<rect width="24" height="24" rx="5" fill="#ef4444"/>'
        '<polygon points="9.5,7.5 16.5,12 9.5,16.5" fill="#ffffff"/>'
        '</svg>'
    )

    def replace_embed(match):
        url = match.group(1).strip()
        return (
            f'\n\n<div class="gb-embed-card">\n'
            f'  {video_svg_icon}'
            f'  <strong class="gb-embed-label">Video havola (YouTube):</strong>\n'
            f'  <a href="{url}" class="gb-embed-link">{url}</a>\n'
            f'</div>\n\n'
        )

    md_content = re.sub(r'\{%\s*embed\s+url="([^"]+)"\s*%\}', replace_embed, md_content)

    # 8. GitBook Tabs
    def replace_tabs(match):
        tabs_inner = match.group(1)
        tab_pattern = r'\{%\s*tab\s+title="([^"]+)"\s*%\}(.*?)\{%\s*endtab\s*%\}'
        rendered_tabs = []
        for tab_match in re.finditer(tab_pattern, tabs_inner, re.DOTALL):
            tab_title = tab_match.group(1)
            tab_body = tab_match.group(2).strip()
            inner_md_parser.reset()
            parsed_tab_body = inner_md_parser.convert(tab_body)
            rendered_tabs.append(
                f'<div class="gb-tab-item">\n'
                f'  <div class="gb-tab-header"><span class="gb-tab-badge">TAB</span> <strong>{tab_title}</strong></div>\n'
                f'  <div class="gb-tab-body">\n{parsed_tab_body}\n  </div>\n'
                f'</div>'
            )
        return f'<div class="gb-tabs-card">\n' + "\n".join(rendered_tabs) + '\n</div>'

    md_content = re.sub(r'\{%\s*tabs\s*%\}(.*?)\{%\s*endtabs\s*%\}', replace_tabs, md_content, flags=re.DOTALL)

    # 9. GitBook Hints
    def replace_hint(match):
        style = match.group(1).lower()
        content = match.group(2).strip()
        icon_svg = SVG_ICONS.get(style, SVG_ICONS["info"])
        inner_md_parser.reset()
        parsed_content = inner_md_parser.convert(content)
        return (
            f'<table class="gb-hint-table gb-hint-{style}">\n'
            f'  <tr>\n'
            f'    <td class="gb-hint-icon-cell">{icon_svg}</td>\n'
            f'    <td class="gb-hint-content-cell">{parsed_content}</td>\n'
            f'  </tr>\n'
            f'</table>'
        )

    md_content = re.sub(r'\{%\s*hint\s+style="([^"]+)"\s*%\}(.*?)\{%\s*endhint\s*%\}', replace_hint, md_content, flags=re.DOTALL)

    # 10. GitBook Code blocks
    def replace_code_tag(match):
        attrs = match.group(1) or ""
        title_m = re.search(r'title="([^"]+)"', attrs)
        if title_m:
            title = title_m.group(1)
            return f"\n\n**[{title}]**\n"
        return "\n"

    md_content = re.sub(r'\{%\s*code\b([^%]*)%\}', replace_code_tag, md_content)
    md_content = re.sub(r'\{%\s*endcode\s*%\}', '\n', md_content)

    # 11. Resolve local image paths
    def resolve_path(src):
        src = src.strip().strip('<>')
        if src.startswith("http://") or src.startswith("https://") or src.startswith("file://") or src.startswith("data:"):
            return src
        abs_path = os.path.normpath(os.path.join(file_dir, src))
        if os.path.exists(abs_path):
            return f"file://{abs_path}"
        return src

    def fix_img_tag(match):
        prefix = match.group(1)
        src = match.group(2)
        suffix = match.group(3)
        return f'{prefix}{resolve_path(src)}{suffix}'

    md_content = re.sub(r'(<img\s+[^>]*src=")([^"]+)(")', fix_img_tag, md_content)

    def fix_md_img(match):
        alt = match.group('alt')
        src = match.group('src_angle') or match.group('src_normal')
        return f'![{alt}]({resolve_path(src)})'

    pattern = r'!\[(?P<alt>[^\]]*)\]\((?:<(?P<src_angle>[^>]+)>|(?P<src_normal>[^)]+(?:\([^)]*\)[^)]*)*))\)'
    md_content = re.sub(pattern, fix_md_img, md_content)

    return md_content


def build_full_html(chapters, workspace_dir, meta,
                    include_front_cover=True,
                    include_back_cover=True,
                    cover_image_path=None,
                    back_cover_image_path=None,
                    text_cover=False,
                    include_readme=False):
    """
    Compile all chapters, cover, and TOC into a unified HTML document.
    """
    pygments_css = HtmlFormatter(style='vs').get_style_defs('.highlight')

    md_parser = markdown.Markdown(
        extensions=['fenced_code', 'codehilite', 'tables', 'nl2br', 'attr_list', 'md_in_html'],
        extension_configs={
            'codehilite': {
                'linenums': True,
                'css_class': 'highlight',
                'guess_lang': False
            }
        }
    )

    # 1. Generate Front Cover Page
    current_date = datetime.datetime.now().strftime("%Y-yil %B")
    cover_html = ""
    if include_front_cover:
        resolved_cover_img = None
        if cover_image_path:
            cand = os.path.normpath(os.path.join(workspace_dir, cover_image_path)) if not os.path.isabs(cover_image_path) else cover_image_path
            if os.path.exists(cand):
                resolved_cover_img = cand

        if resolved_cover_img and not text_cover:
            cover_html = f"""
<div class="cover-image-container">
  <img src="file://{os.path.abspath(resolved_cover_img)}" alt="Cover" />
</div>
"""
        else:
            cover_html = f"""
<div class="cover-container">
  <div>
    <span class="cover-badge">{meta.get('badge', 'ENTRY ASOSIDA PYTHON O‘RGANISH')}</span>
    <h1 class="cover-title">{meta['title']}</h1>
    <p class="cover-subtitle">{meta['subtitle']}</p>
    <div class="cover-divider"></div>
  </div>
  <div class="cover-footer">
    <p><strong>Muallif:</strong> {meta['author']}</p>
    {f"<p><strong>O'zbek tiliga tarjima:</strong> {meta['translator']}</p>" if meta.get('translator') else ""}
    <p><strong>Versiya / Sana:</strong> v1.3 / {current_date}</p>
    <p><strong>Litsenziya:</strong> {meta.get('license', 'Creative Commons BY-NC-SA 4.0')}</p>
  </div>
</div>
"""

    # 2. Generate TOC Items and Chapter Content
    toc_items = []
    chapter_sections = []
    pending_anchors = []

    for idx, chap in enumerate(chapters):
        chap_id = f"chap-{idx}"
        chap_level = chap["level"]
        chap_title = chap["title"]
        file_path = chap["full_path"]
        rel_path = chap["rel_path"]

        # If front cover is included, root README.md containing only the cover image is omitted to prevent duplicate covers
        if include_front_cover and not include_readme and (rel_path == "README.md" or os.path.basename(file_path) == "README.md" and chap_level == 0 and idx == 0):
            pending_anchors.append(chap_id)
            continue

        toc_class = f"toc-item toc-item-level-{chap_level}"
        toc_items.append(f'<li class="{toc_class}"><a href="#{chap_id}">{chap_title}</a></li>')

        if not os.path.exists(file_path):
            print(f"Warning: File {file_path} not found, skipping content.")
            pending_anchors.append(chap_id)
            continue

        with open(file_path, "r", encoding="utf-8") as f:
            raw_md = f.read()

        if not raw_md.strip():
            pending_anchors.append(chap_id)
            continue

        processed_md = preprocess_gitbook_markdown(raw_md, os.path.dirname(file_path), workspace_dir)
        md_parser.reset()
        body_html = md_parser.convert(processed_md)

        if not body_html.strip():
            pending_anchors.append(chap_id)
            continue

        anchors_html = "".join(f'<span id="{a}"></span>' for a in pending_anchors)
        pending_anchors = []

        chapter_sections.append(
            f'<section class="chapter" id="{chap_id}">\n{anchors_html}\n{body_html}\n</section>'
        )

    if pending_anchors and chapter_sections:
        anchors_html = "".join(f'<span id="{a}"></span>' for a in pending_anchors)
        chapter_sections[-1] = chapter_sections[-1] + f"\n{anchors_html}"

    toc_html = f"""
<div class="toc-page">
  <h2 class="toc-heading">Mundarija (Table of Contents)</h2>
  <ul class="toc-list">
    {"".join(toc_items)}
  </ul>
</div>
"""

    # 3. Generate Back Cover Page
    back_cover_html = ""
    if include_back_cover:
        resolved_back_cover_img = None
        if back_cover_image_path:
            cand = os.path.normpath(os.path.join(workspace_dir, back_cover_image_path)) if not os.path.isabs(back_cover_image_path) else back_cover_image_path
            if os.path.exists(cand):
                resolved_back_cover_img = cand

        if resolved_back_cover_img and not text_cover:
            back_cover_html = f"""
<div class="back-cover-image-container">
  <img src="file://{os.path.abspath(resolved_back_cover_img)}" alt="Back Cover" />
</div>
"""
        else:
            back_cover_html = f"""
<div class="back-cover-container">
  <div>
    <span class="back-badge">{meta.get('badge', 'ENTRY & PYGAME ZERO BILAN PYTHON')}</span>
    <h2 class="back-title">"Pygame Zero" yordamida<br>Python dasturlashni o‘rganish</h2>
    <p class="back-desc">
      Ushbu kitob quruq sintaksis va grammatikaga yo‘naltirilgan zerikarli darsliklar o‘rniga,
      Entry blokli kodlashdagi 7 ta qiziqarli va taniqli loyihani Python hamda Pygame Zero
      kutubxonasi yordamida bosqichma-bosqich klonlash orqali haqiqiy matnli dasturlashni amaliy o‘rgatadi.
    </p>

    <div class="back-features">
      <div class="feature-item">
        <div class="feature-title">✔ Entry asosidagi 7 ta amaliy loyiha</div>
        <p class="feature-text">Kuchuk va mushuk salomlashishi, gul yasash, robot changyutgich, rasm chizish taxtasi, sakrash hisoblagichi, xazina sandig‘i va ko‘rsichqon o‘yini.</p>
      </div>
      <div class="feature-item">
        <div class="feature-title">✔ Zamonaviy o‘yin sikli va bloklamaydigan (Non-blocking) kodlash</div>
        <p class="feature-text">Ekranni muzlatib qo‘ymaydigan Game Loop, soat (clock) yordamchilari, FPS kadrlari va hodisalarga asoslangan ilg‘or dasturlash tamoyillari.</p>
      </div>
      <div class="feature-item">
        <div class="feature-title">✔ Foydali ilovalar va amaliy vositalar</div>
        <p class="feature-text">Mu muharririning tezkor tugmalari, o‘yin loyihalarini mustaqil .exe dasturiga aylantirish va ilg‘or suhbat boshqaruvi bo‘yicha to‘liq qo‘llanma.</p>
      </div>
    </div>

    <div class="back-target">
      <strong>Mo‘ljallangan kitobxonlar:</strong> Blokli kodlashdan (Entry / Scratch) matnli kodlashga endi o‘tmoqchi bo‘lganlar, dasturlashni loyihalar orqali o‘rganuvchi o‘quvchilar va informatika o‘qituvchilari.
    </div>
  </div>

  <div class="back-footer">
    <div>
      <p style="margin:0 0 4px 0;"><strong>Muallif:</strong> {meta['author']}</p>
      {f"<p style='margin:0 0 4px 0;'><strong>O'zbek tiliga tarjima:</strong> {meta['translator']}</p>" if meta.get('translator') else ""}
      <p style="margin:0;"><strong>Litsenziya:</strong> {meta.get('license', 'Creative Commons BY-NC-SA 4.0')}</p>
    </div>
    <div style="font-size: 8.5pt; color: #94a3b8; text-align: right;">
      Python & Pygame Zero Guide<br>
      Entry Basic Clone Edition
    </div>
  </div>
</div>
"""

    clean_css_title = meta['title'].replace('\\', '\\\\').replace('"', '\\"')
    rendered_css = BASE_CSS.replace("__BOOK_TITLE__", clean_css_title)

    doc_html = f"""<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<title>{html.escape(meta['title'])}</title>
<style>
{rendered_css}
{pygments_css}
</style>
</head>
<body>
{cover_html}
{toc_html}
{"".join(chapter_sections)}
{back_cover_html}
</body>
</html>
"""

    return fix_img_attributes(remove_data_hidden_table_columns(doc_html))


def remove_data_hidden_table_columns(html_content):
    """
    Remove table columns marked with data-hidden attribute in GitBook tables,
    including the corresponding <td> cells in each row.
    """
    if "data-hidden" not in html_content:
        return html_content

    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html_content, "html.parser")
    tables = soup.find_all("table")

    for table in tables:
        hidden_indices = set()
        thead = table.find("thead")
        if thead:
            for tr in thead.find_all("tr"):
                for idx, cell in enumerate(tr.find_all(["th", "td"])):
                    if cell.has_attr("data-hidden"):
                        hidden_indices.add(idx)
        else:
            first_tr = table.find("tr")
            if first_tr:
                for idx, cell in enumerate(first_tr.find_all(["th", "td"])):
                    if cell.has_attr("data-hidden"):
                        hidden_indices.add(idx)

        if not hidden_indices:
            continue

        for tr in table.find_all("tr"):
            cells = tr.find_all(["th", "td"])
            for idx in sorted(hidden_indices, reverse=True):
                if idx < len(cells):
                    cells[idx].decompose()

    return str(soup)


def fix_img_attributes(html_content):
    """
    Ensure WeasyPrint strictly respects HTML 'width' and 'height' attributes on <img> tags
    by mapping them to inline CSS styles (e.g., style="width: 275px;").
    """
    def replace_img(match):
        tag = match.group(0)
        w_match = re.search(r"""\bwidth=["\']([^"\']+)["\']""", tag)
        h_match = re.search(r"""\bheight=["\']([^"\']+)["\']""", tag)
        style_match = re.search(r"""\bstyle=["\']([^"\']*)["\']""", tag)

        style_val = style_match.group(1).rstrip("; ") if style_match else ""
        new_styles = []
        if style_val:
            new_styles.append(style_val)

        if w_match and "width" not in style_val:
            w = w_match.group(1).strip()
            if w.isdigit() or not any(w.endswith(u) for u in ["px", "%", "em", "rem", "pt"]):
                new_styles.append(f"width: {w}px")
            else:
                new_styles.append(f"width: {w}")

        if h_match and "height" not in style_val:
            h = h_match.group(1).strip()
            if h.isdigit() or not any(h.endswith(u) for u in ["px", "%", "em", "rem", "pt"]):
                new_styles.append(f"height: {h}px")
            else:
                new_styles.append(f"height: {h}")

        if not new_styles:
            return tag

        merged_style = "; ".join(new_styles) + ";"
        if style_match:
            tag = re.sub(r"""\bstyle=["\'][^"\']*["\']""", f'style="{merged_style}"', tag)
        else:
            tag = f'<img style="{merged_style}" ' + tag[5:]

        return tag

    return re.sub(r'<img\b[^>]*>', replace_img, html_content)


def convert_gitbook_to_pdf(summary_path="SUMMARY.md",
                           output_path="pub/pdf/Pygame_Zero_yordamida_Python_organish.pdf",
                           title='"Pygame Zero" yordamida Python o\'rganish',
                           subtitle="Entry boshlang'ich kitobidagi 7 ta misoldan foydalanib Pythonni o'rganamiz",
                           author="JJ (comseong@gmail.com)",
                           translator="Komron (knmv2311@gmail.com)",
                           badge="ENTRY ASOSIDA PYTHON O‘RGANISH",
                           cover_image=".gitbook/assets/By 7 Entry examples, Learn Python_Cover (1080 x 1350px-A4).png",
                           back_cover_image=None,
                           text_cover=False,
                           include_front_cover=True,
                           include_back_cover=True,
                           include_readme=False,
                           html_only=False,
                           keep_html=False):
    """
    Main conversion routine.
    """
    workspace_dir = os.path.abspath(os.path.dirname(summary_path) or ".")
    abs_summary = os.path.abspath(summary_path)
    abs_output = os.path.abspath(output_path)

    os.makedirs(os.path.dirname(abs_output), exist_ok=True)

    meta = {
        "title": title,
        "subtitle": subtitle,
        "author": author,
        "translator": translator,
        "badge": badge,
        "license": "Creative Commons BY-NC-SA 4.0"
    }

    print("=" * 60)
    print(" GitBook to PDF 1-Shot Converter (Entry & Pygame Zero)")
    print("=" * 60)
    print(f"• SUMMARY File : {abs_summary}")
    print(f"• Output PDF   : {abs_output}")
    print(f"• Workspace    : {workspace_dir}")
    print(f"• Cover Image  : {cover_image if cover_image and os.path.exists(os.path.join(workspace_dir, cover_image)) else 'Not found / Typographic'}")
    print(f"• Front Cover  : {'Included' if include_front_cover else 'Excluded'}")
    print(f"• Back Cover   : {'Included' if include_back_cover else 'Excluded'}")
    print("-" * 60)

    # 1. Parse SUMMARY.md
    print("1. Parsing SUMMARY.md...")
    chapters = parse_summary(abs_summary, workspace_dir)
    print(f"   Found {len(chapters)} chapter entries.")

    # 2. Build Unified HTML
    print("2. Preprocessing GitBook markdown & building HTML...")
    full_html = build_full_html(
        chapters, workspace_dir, meta,
        include_front_cover=include_front_cover,
        include_back_cover=include_back_cover,
        cover_image_path=cover_image,
        back_cover_image_path=back_cover_image,
        text_cover=text_cover,
        include_readme=include_readme
    )

    html_path = os.path.splitext(abs_output)[0] + ".html"
    if html_only or keep_html:
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(full_html)
        print(f"   HTML saved to: {html_path}")
        if html_only:
            print("Finished (HTML-only mode).")
            return

    # 3. Render PDF via WeasyPrint
    print("3. Rendering PDF via WeasyPrint engine...")
    start_time = datetime.datetime.now()

    weasy_doc = HTML(string=full_html, base_url=workspace_dir)
    weasy_doc.write_pdf(abs_output)

    duration = (datetime.datetime.now() - start_time).total_seconds()
    print(f"   PDF generated in {duration:.1f}s.")

    # 4. Verify Generated PDF
    if os.path.exists(abs_output):
        reader = PdfReader(abs_output)
        page_count = len(reader.pages)
        file_size_mb = os.path.getsize(abs_output) / (1024 * 1024)
        print("-" * 60)
        print("🎉 SUCCESS: PDF generated successfully!")
        print(f"• File Path   : {abs_output}")
        print(f"• Total Pages : {page_count} pages")
        print(f"• File Size   : {file_size_mb:.2f} MB")
        print("=" * 60)
    else:
        print(f"Error: Expected output {abs_output} was not created.", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Convert GitBook project directly to a single PDF book.")
    parser.add_argument("--summary", default="SUMMARY.md", help="Path to SUMMARY.md (default: SUMMARY.md)")
    parser.add_argument("--output", default="pub/pdf/Pygame_Zero_yordamida_Python_organish.pdf", help="Output PDF path")
    parser.add_argument("--title", default='"Pygame Zero" yordamida Python o\'rganish', help="Book title")
    parser.add_argument("--subtitle", default="Entry boshlang'ich kitobidagi 7 ta misoldan foydalanib Pythonni o'rganamiz", help="Book subtitle")
    parser.add_argument("--author", default="JJ (comseong@gmail.com)", help="Author info")
    parser.add_argument("--translator", default="Komron (knmv2311@gmail.com)", help="Translator info")
    parser.add_argument("--badge", default="ENTRY ASOSIDA PYTHON O‘RGANISH", help="Cover badge text")
    parser.add_argument("--cover-image", default=".gitbook/assets/By 7 Entry examples, Learn Python_Cover (1080 x 1350px-A4).png", help="Path to front cover image")
    parser.add_argument("--back-cover-image", default=None, help="Path to back cover image")
    parser.add_argument("--text-cover", action="store_true", help="Force CSS gradient typography cover instead of image cover")
    parser.add_argument("--include-readme", action="store_true", help="Include root README.md in body even if front cover is generated")
    parser.add_argument("--no-cover", action="store_true", help="Exclude both front and back covers")
    parser.add_argument("--no-front-cover", action="store_true", help="Exclude front cover only")
    parser.add_argument("--no-back-cover", action="store_true", help="Exclude back cover only")
    parser.add_argument("--html-only", action="store_true", help="Generate HTML only without rendering PDF")
    parser.add_argument("--keep-html", action="store_true", help="Keep intermediate HTML alongside PDF")

    args = parser.parse_args()

    include_front_cover = not (args.no_cover or args.no_front_cover)
    include_back_cover = not (args.no_cover or args.no_back_cover)

    convert_gitbook_to_pdf(
        summary_path=args.summary,
        output_path=args.output,
        title=args.title,
        subtitle=args.subtitle,
        author=args.author,
        translator=args.translator,
        badge=args.badge,
        cover_image=args.cover_image,
        back_cover_image=args.back_cover_image,
        text_cover=args.text_cover,
        include_front_cover=include_front_cover,
        include_back_cover=include_back_cover,
        include_readme=args.include_readme,
        html_only=args.html_only,
        keep_html=args.keep_html
    )


if __name__ == "__main__":
    main()
