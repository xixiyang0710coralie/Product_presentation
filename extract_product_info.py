#!/usr/bin/env python3
"""
提取产品文档信息（PPTX和PDF）
"""
import os
from pptx import Presentation
import PyPDF2
import pdfplumber

def read_pptx(file_path):
    """读取PPTX文件"""
    try:
        prs = Presentation(file_path)
        text_content = []
        for i, slide in enumerate(prs.slides):
            slide_text = []
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    slide_text.append(shape.text.strip())
            if slide_text:
                text_content.append(f"=== 第{i+1}页 ===\n" + "\n".join(slide_text))
        return "\n\n".join(text_content)
    except Exception as e:
        return f"读取PPTX失败: {str(e)}"

def read_pdf(file_path):
    """读取PDF文件"""
    try:
        text_content = []
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text and text.strip():
                    text_content.append(f"=== 第{i+1}页 ===\n{text}")
        return "\n\n".join(text_content)
    except Exception as e:
        return f"读取PDF失败: {str(e)}"

def main():
    files = [
        ("/Users/kennshin/Desktop/教企产品/TRTC实时音视频/实时音视频 TRTC 产品介绍（对外面客版）.pptx", "PPTX"),
        ("/Users/kennshin/Desktop/教企产品/TRTC实时音视频/TRTC ASR产品介绍V2_20260527.pptx", "PPTX"),
        ("/Users/kennshin/Desktop/教企产品/语音识别ASR/02[公开] 语音识别_ASR公有云_产品介绍（对外）_杨茜茜_coralieyang.pdf", "PDF"),
        ("/Users/kennshin/Desktop/教企产品/IM即时通信/腾讯云海外短信产品简介(对外中文版).pptx", "PPTX"),
        ("/Users/kennshin/Desktop/教企产品/VOD/1212教育-AI-云点播产品简介（对外）.pdf", "PDF"),
        ("/Users/kennshin/Desktop/教企产品/VOD/【可对外】02腾讯云点播VOD产品介绍_杨茜茜_coralieyang.pdf", "PDF"),
        ("/Users/kennshin/Desktop/教企产品/语音合成TTS/02[公开] 语音合成_公有云_产品介绍（对外面客版）_杨茜茜_coralieyang.pdf", "PDF"),
    ]
    
    output_dir = "/Users/kennshin/WorkBuddy/2026-06-08-14-37-59/product_extracts"
    os.makedirs(output_dir, exist_ok=True)
    
    for file_path, file_type in files:
        file_name = os.path.basename(file_path)
        product_name = file_name.split("_")[0] if "_" in file_name else file_name.split("（")[0]
        
        print(f"正在读取: {file_name}")
        
        if file_type == "PPTX":
            content = read_pptx(file_path)
        else:
            content = read_pdf(file_path)
        
        # 保存提取的内容
        output_file = os.path.join(output_dir, f"{product_name}_提取内容.txt")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"文件: {file_name}\n")
            f.write(f"类型: {file_type}\n")
            f.write("="*80 + "\n\n")
            f.write(content)
        
        print(f"  已保存到: {output_file}")
    
    print("\n所有文件读取完成！")

if __name__ == "__main__":
    main()
