#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""读取Word文档内容的工具脚本"""

from docx import Document
import sys

def read_docx(file_path):
    """读取docx文件并打印内容"""
    try:
        doc = Document(file_path)

        print(f"=" * 80)
        print(f"文档：{file_path}")
        print(f"=" * 80)
        print()

        # 打印段落内容
        for i, para in enumerate(doc.paragraphs, 1):
            if para.text.strip():
                # 打印段落样式
                style = para.style.name if para.style else "Normal"
                print(f"[段落 {i}] [{style}]")
                print(para.text)
                print()

        # 打印表格内容
        if doc.tables:
            print("\n" + "=" * 80)
            print("表格内容：")
            print("=" * 80)
            for table_idx, table in enumerate(doc.tables, 1):
                print(f"\n表格 {table_idx}:")
                for row_idx, row in enumerate(table.rows):
                    row_data = [cell.text.strip() for cell in row.cells]
                    print(f"  行 {row_idx + 1}: {' | '.join(row_data)}")

    except Exception as e:
        print(f"错误：无法读取文件 {file_path}")
        print(f"错误信息：{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python read_docx.py <docx文件路径>")
        sys.exit(1)

    read_docx(sys.argv[1])
