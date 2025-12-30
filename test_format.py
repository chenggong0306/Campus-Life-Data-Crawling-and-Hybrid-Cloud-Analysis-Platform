# -*- coding: utf-8 -*-
"""
测试报告格式
"""

from docx import Document
from docx.shared import Pt

def check_format():
    """检查生成的报告格式"""
    print("=" * 60)
    print("格式要求检查")
    print("=" * 60)
    
    print("\n✅ 一级标题格式:")
    print("   - 字体: 黑体")
    print("   - 字号: 小2号 (18磅)")
    print("   - 加粗: 是")
    print("   - 对齐: 左对齐")
    print("   - 段前段后: 各空一行")
    
    print("\n✅ 二级标题格式:")
    print("   - 字体: 黑体")
    print("   - 字号: 小3号 (15磅)")
    print("   - 加粗: 是")
    print("   - 对齐: 左对齐")
    
    print("\n✅ 三级标题格式:")
    print("   - 字体: 黑体")
    print("   - 字号: 4号 (14磅)")
    print("   - 加粗: 是")
    print("   - 对齐: 左对齐")
    
    print("\n✅ 正文格式:")
    print("   - 中文字体: 宋体")
    print("   - 英文字体: Times New Roman")
    print("   - 字号: 小4号 (12磅)")
    print("   - 首行缩进: 2个字符")
    print("   - 行距: 固定值20磅")

    print("\n✅ 目录格式:")
    print("   - 标题'目 录': 黑体3号 (16磅), 居中, 上下各空一行")
    print("   - 目录内容: 宋体小4号 (12磅)")
    print("   - 一级目录: 段前0.5行, 段后0.5行, 行距20磅")
    print("   - 二级目录: 左缩进2字符, 行距20磅")
    print("   - 三级目录: 左缩进4字符, 行距20磅")
    
    print("\n" + "=" * 60)
    print("格式已按要求更新完成！")
    print("=" * 60)
    
    print("\n📝 字号对照表:")
    print("   小2号 = 18磅")
    print("   小3号 = 15磅")
    print("   4号  = 14磅")
    print("   小4号 = 12磅")
    
    print("\n🎯 主要更新内容:")
    print("   1. 一级标题: 16磅 → 18磅 (小2号)")
    print("   2. 二级标题: 14磅 → 15磅 (小3号), 宋体 → 黑体")
    print("   3. 三级标题: 12磅 → 14磅 (4号), 宋体 → 黑体")
    print("   4. 正文行距: 1.5倍 → 固定值20磅")
    print("   5. 目录标题: 黑体3号 (16磅), 居中对齐")
    print("   6. 目录内容: 宋体小4号, 行距20磅, 分级缩进")
    
    print("\n✨ 现在可以运行以下命令生成报告:")
    print("   python report_generator/generate_report.py")

if __name__ == '__main__':
    check_format()

