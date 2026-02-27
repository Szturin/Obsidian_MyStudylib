#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""提取Word文档内容并保存为文本文件"""

from docx import Document
import sys
import json

def extract_docx_to_json(file_path, output_file):
    """提取docx文件内容到JSON格式"""
    try:
        doc = Document(file_path)

        data = {
            "文件名": file_path,
            "段落": [],
            "表格": []
        }

        # 提取段落
        for i, para in enumerate(doc.paragraphs, 1):
            if para.text.strip():
                data["段落"].append({
                    "序号": i,
                    "样式": para.style.name if para.style else "Normal",
                    "内容": para.text
                })

        # 提取表格
        for table_idx, table in enumerate(doc.tables, 1):
            table_data = {"表格序号": table_idx, "行": []}
            for row in table.rows:
                row_data = [cell.text.strip() for cell in row.cells]
                table_data["行"].append(row_data)
            data["表格"].append(table_data)

        # 保存到文件
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"已成功提取文档内容到：{output_file}")
        return data

    except Exception as e:
        print(f"错误：{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python extract_docx.py <docx文件路径>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = input_file.replace('.docx', '_extracted.json')
    extract_docx_to_json(input_file, output_file)
