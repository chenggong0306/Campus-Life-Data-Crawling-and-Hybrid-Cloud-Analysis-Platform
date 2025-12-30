# -*- coding: utf-8 -*-
"""
江苏师范大学科文学院 课程报告生成器
根据模板生成Word文档报告
"""

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement
import os


def set_run_font(run, font_name_cn='宋体', font_name_en='Times New Roman', size=12, bold=False):
    """设置run的字体"""
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = font_name_en
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name_cn)


def add_page_break(doc):
    """添加分页符"""
    doc.add_page_break()


def create_header(doc, text="江苏师范大学科文学院"):
    """创建页眉"""
    section = doc.sections[0]
    header = section.header
    paragraph = header.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(text)
    set_run_font(run, '宋体', 'Times New Roman', 10.5)
    run.font.color.rgb = RGBColor(0, 51, 102)  # 深蓝色


def add_cover_page(doc, info):
    """添加封面页"""
    # 学校名称
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("江苏师范大学科文学院")
    set_run_font(run, '华文行楷', 'Times New Roman', 28, bold=True)
    run.font.color.rgb = RGBColor(0, 51, 102)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("JIANGSU NORMAL UNIVERSITY KEWEN COLLEGE")
    set_run_font(run, 'Times New Roman', 'Times New Roman', 12)
    
    # 课程名称
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"《{info.get('course_name', '云计算与大数据技术')}》")
    set_run_font(run, '华文行楷', 'Times New Roman', 36, bold=True)
    run.font.color.rgb = RGBColor(0, 51, 102)
    
    # 空行
    for _ in range(4):
        doc.add_paragraph()
    
    # 信息表格
    fields = [
        ('题    目：', info.get('title', '')),
        ('姓    名：', info.get('name', '')),
        ('专    业：', info.get('major', '')),
        ('年    级：', info.get('grade', '')),
        ('学    号：', info.get('student_id', '')),
        ('授课教师：', info.get('teacher', '')),
    ]
    
    table = doc.add_table(rows=len(fields), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    for i, (label, value) in enumerate(fields):
        row = table.rows[i]
        cell1 = row.cells[0]
        cell2 = row.cells[1]
        
        p1 = cell1.paragraphs[0]
        run1 = p1.add_run(label)
        set_run_font(run1, '宋体', 'Times New Roman', 14, bold=True)
        
        p2 = cell2.paragraphs[0]
        run2 = p2.add_run(value)
        set_run_font(run2, '宋体', 'Times New Roman', 14)
        # 添加下划线效果
        p2.add_run('_' * max(0, 20 - len(value)))
    
    # 底部学校名称
    for _ in range(6):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("江苏师范大学科文学院印制")
    set_run_font(run, '宋体', 'Times New Roman', 12)
    run.font.color.rgb = RGBColor(0, 51, 102)


def add_abstract_page(doc, title, abstract_text, keywords):
    """添加摘要页"""
    add_page_break(doc)
    
    # 标题
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(title)
    set_run_font(run, '黑体', 'Times New Roman', 16, bold=True)
    
    doc.add_paragraph()
    
    # 摘要标题
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("摘  要")
    set_run_font(run, '黑体', 'Times New Roman', 14, bold=True)
    
    # 摘要内容
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)  # 首行缩进2字符
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY  # 固定值
    p.paragraph_format.line_spacing = Pt(20)  # 行距20磅
    run = p.add_run(abstract_text)
    set_run_font(run, '宋体', 'Times New Roman', 12)
    
    doc.add_paragraph()
    
    # 关键词
    p = doc.add_paragraph()
    run1 = p.add_run("关键词：")
    set_run_font(run1, '黑体', 'Times New Roman', 12, bold=True)
    run2 = p.add_run(keywords)
    set_run_font(run2, '宋体', 'Times New Roman', 12)


def add_toc_page(doc):
    """添加目录页 - 黑体3号居中，上下各空一行"""
    add_page_break(doc)

    # "目 录"标题 - 黑体3号（16磅），居中对齐，上下各空一行
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)  # 段前空一行
    p.paragraph_format.space_after = Pt(12)   # 段后空一行
    run = p.add_run("目  录")
    set_run_font(run, '黑体', 'Times New Roman', 16, bold=True)  # 3号=16磅

    # 添加目录域代码
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY  # 固定值
    paragraph.paragraph_format.line_spacing = Pt(20)  # 行距20磅
    run = paragraph.add_run()
    fld_char_begin = OxmlElement('w:fldChar')
    fld_char_begin.set(qn('w:fldCharType'), 'begin')

    instr_text = OxmlElement('w:instrText')
    instr_text.text = 'TOC \\o "1-3" \\h \\z \\u'

    fld_char_end = OxmlElement('w:fldChar')
    fld_char_end.set(qn('w:fldCharType'), 'end')

    run._r.append(fld_char_begin)
    run._r.append(instr_text)
    run._r.append(fld_char_end)


def add_heading1(doc, text):
    """添加一级标题 - 黑体小2号加粗，左对齐，段前段后各空一行"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)  # 段前空一行
    p.paragraph_format.space_after = Pt(12)   # 段后空一行
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    set_run_font(run, '黑体', 'Times New Roman', 18, bold=True)  # 小2号=18磅
    # 添加到目录
    p.style = doc.styles['Heading 1']
    return p


def add_heading2(doc, text):
    """添加二级标题 - 黑体小3号加粗"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    set_run_font(run, '黑体', 'Times New Roman', 15, bold=True)  # 小3号=15磅
    p.style = doc.styles['Heading 2']
    return p


def add_heading3(doc, text):
    """添加三级标题 - 黑体4号加粗"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    set_run_font(run, '黑体', 'Times New Roman', 14, bold=True)  # 4号=14磅
    p.style = doc.styles['Heading 3']
    return p


def add_body_text(doc, text):
    """添加正文 - 中文宋体小4号，英文Times New Roman小4号，首行缩进2字符，行距固定值20磅"""
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)  # 首行缩进2字符
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY  # 固定值
    p.paragraph_format.line_spacing = Pt(20)  # 行距20磅
    run = p.add_run(text)
    set_run_font(run, '宋体', 'Times New Roman', 12)  # 小4号=12磅
    return p


def add_figure(doc, image_path, caption, fig_num):
    """添加图片和图注"""
    if os.path.exists(image_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(image_path, width=Inches(4.5))

    # 图注
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"图{fig_num} {caption}")
    set_run_font(run, '宋体', 'Times New Roman', 10.5)


def add_table_caption(doc, caption, table_num):
    """添加表格标题"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"表{table_num} {caption}")
    set_run_font(run, '宋体', 'Times New Roman', 10.5)


def setup_styles(doc):
    """设置文档样式"""
    # 设置默认字体
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    style.font.size = Pt(12)

    # 设置标题1样式 - 黑体小2号（18磅）
    if 'Heading 1' in doc.styles:
        h1_style = doc.styles['Heading 1']
        h1_style.font.name = 'Times New Roman'
        h1_style._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        h1_style.font.size = Pt(18)  # 小2号=18磅
        h1_style.font.bold = True
        h1_style.font.color.rgb = RGBColor(0, 0, 0)

    # 设置标题2样式 - 黑体小3号（15磅）
    if 'Heading 2' in doc.styles:
        h2_style = doc.styles['Heading 2']
        h2_style.font.name = 'Times New Roman'
        h2_style._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')  # 改为黑体
        h2_style.font.size = Pt(15)  # 小3号=15磅
        h2_style.font.bold = True
        h2_style.font.color.rgb = RGBColor(0, 0, 0)

    # 设置标题3样式 - 黑体4号（14磅）
    if 'Heading 3' in doc.styles:
        h3_style = doc.styles['Heading 3']
        h3_style.font.name = 'Times New Roman'
        h3_style._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        h3_style.font.size = Pt(14)  # 4号=14磅
        h3_style.font.bold = True
        h3_style.font.color.rgb = RGBColor(0, 0, 0)

    # 设置目录样式 - 宋体小4号（12磅）
    # TOC 1 - 一级目录（对应Heading 1）
    if 'TOC 1' in doc.styles:
        toc1_style = doc.styles['TOC 1']
        toc1_style.font.name = 'Times New Roman'
        toc1_style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        toc1_style.font.size = Pt(12)  # 小4号=12磅
        toc1_style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        toc1_style.paragraph_format.line_spacing = Pt(20)  # 行距20磅
        toc1_style.paragraph_format.space_before = Pt(6)  # 段前0.5行
        toc1_style.paragraph_format.space_after = Pt(6)   # 段后0.5行

    # TOC 2 - 二级目录（对应Heading 2）
    if 'TOC 2' in doc.styles:
        toc2_style = doc.styles['TOC 2']
        toc2_style.font.name = 'Times New Roman'
        toc2_style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        toc2_style.font.size = Pt(12)  # 小4号=12磅
        toc2_style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        toc2_style.paragraph_format.line_spacing = Pt(20)  # 行距20磅
        toc2_style.paragraph_format.left_indent = Cm(0.74)  # 左缩进2字符

    # TOC 3 - 三级目录（对应Heading 3）
    if 'TOC 3' in doc.styles:
        toc3_style = doc.styles['TOC 3']
        toc3_style.font.name = 'Times New Roman'
        toc3_style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        toc3_style.font.size = Pt(12)  # 小4号=12磅
        toc3_style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        toc3_style.paragraph_format.line_spacing = Pt(20)  # 行距20磅
        toc3_style.paragraph_format.left_indent = Cm(1.48)  # 左缩进4字符


def generate_report(info, output_path='report.docx'):
    """生成完整报告"""
    doc = Document()

    # 设置页面边距
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)

    # 设置样式
    setup_styles(doc)

    # 1. 封面页
    add_cover_page(doc, info)

    # 2. 摘要页
    add_abstract_page(
        doc,
        info.get('title', ''),
        info.get('abstract', '摘要内容...'),
        info.get('keywords', '关键词1；关键词2；关键词3')
    )

    # 3. 目录页
    add_toc_page(doc)

    # 创建页眉(从第二节开始)
    create_header(doc)

    # 4. 正文
    add_page_break(doc)

    # 第1章 绪论
    add_heading1(doc, "1 绪论")
    add_body_text(doc, info.get('chapter1_intro', '（正文内容）请在此处填写绪论部分的内容...'))

    add_heading2(doc, "1.1 研究背景与意义")
    add_body_text(doc, info.get('section1_1', '（正文内容）...'))

    add_heading2(doc, "1.2 本文研究方法")
    add_body_text(doc, info.get('section1_2', '（正文内容）...'))

    add_heading2(doc, "1.3 数据来源分析与可行性")
    add_body_text(doc, info.get('section1_3', '（正文内容）...'))

    add_heading2(doc, "1.4 本章小结")
    add_body_text(doc, info.get('section1_4', '（正文内容）...'))

    # 第2章 相关理论与技术
    add_page_break(doc)
    add_heading1(doc, "2 相关理论与技术")

    add_heading2(doc, "2.1 二级标题")
    add_body_text(doc, '（正文内容）...')

    add_heading3(doc, "2.1.1 三级标题")
    add_body_text(doc, '（正文内容）...')

    # 第3章 项目需求分析与概要设计
    add_page_break(doc)
    add_heading1(doc, "3 项目需求分析与概要设计")

    add_heading2(doc, "3.1 需求分析")
    add_body_text(doc, '（正文内容）...')

    add_heading2(doc, "3.2 架构设计")
    add_body_text(doc, '（正文内容）...')

    add_heading2(doc, "3.3 本章小结")
    add_body_text(doc, '（正文内容）...')

    # 第4章 详细设计
    add_page_break(doc)
    add_heading1(doc, "4 详细设计")

    add_heading2(doc, "4.1 XXXXXXXXX")
    add_body_text(doc, '（正文内容）...')

    # 第5章 总结与展望
    add_page_break(doc)
    add_heading1(doc, "5 总结与展望")
    add_body_text(doc, info.get('conclusion', '（正文内容）...'))

    # 课程收获
    add_page_break(doc)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("课程收获")
    set_run_font(run, '黑体', 'Times New Roman', 16, bold=True)
    run.font.color.rgb = RGBColor(0, 51, 102)

    add_body_text(doc, info.get('course_gain', '（正文内容）...'))

    # 保存文档
    doc.save(output_path)
    print(f"✅ 报告已生成: {output_path}")
    return output_path


# 完整报告内容
REPORT_CONTENT = {
    'course_name': '云计算与大数据技术',
    'title': '校园图书馆借阅数据分析平台设计与实现',
    'name': '',  # 请填写
    'major': '',  # 请填写
    'grade': '',  # 请填写
    'student_id': '',  # 请填写
    'teacher': '',  # 请填写

    'abstract': '''随着高校信息化建设的不断推进，图书馆积累了海量的借阅数据。如何有效利用这些数据，挖掘其中蕴含的价值信息，为图书馆资源配置和服务优化提供决策支持，成为当前高校图书馆管理的重要课题。本文设计并实现了一个校园图书馆借阅数据分析平台，采用Python Playwright框架实现图书馆网站数据爬取，通过网络监听技术拦截图书馆系统内部API接口，获取真实的借阅历史数据和读者类型分布数据。使用SQLite数据库进行数据存储，设计了books、book_holdings、borrow_history、loan_analysis等核心数据表。基于FastAPI构建RESTful后端服务，实现了dashboard、books、prediction三个模块的API接口。运用React、TypeScript和ECharts技术栈构建前端可视化大屏，封装了折线图、柱状图、饼图、仪表盘、词云图等图表组件。系统实现了图书数据采集、借阅趋势分析、热门图书排行、分类统计、图书搜索、数据导出以及借阅预测等核心功能。在预测算法方面，采用多项式回归和Holt双参数指数平滑法，结合季节性调整因子，计算95%置信区间，提升了预测的准确性和可信度。通过数据可视化技术，将图书馆借阅数据以直观的图表形式呈现，帮助管理人员全面了解馆藏利用情况，为图书采购、资源调配和读者服务提供数据支撑。''',

    'keywords': '图书馆；数据分析；数据可视化；Playwright；借阅预测；React；FastAPI；ECharts',
}


def generate_full_report(info, output_path='course_report.docx'):
    """生成包含完整内容的报告"""
    doc = Document()

    # 设置页面边距
    section = doc.sections[0]
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)

    # 设置样式
    setup_styles(doc)

    # 1. 封面页
    add_cover_page(doc, info)

    # 2. 摘要页
    add_abstract_page(doc, info.get('title', ''), info.get('abstract', ''), info.get('keywords', ''))

    # 3. 目录页
    add_toc_page(doc)

    # 创建页眉
    create_header(doc)

    # ========== 第1章 绪论 ==========
    add_page_break(doc)
    add_heading1(doc, "1 绪论")

    add_body_text(doc, "随着云计算和大数据技术的快速发展，数据驱动的决策模式已经渗透到社会各个领域。高校图书馆作为学校的文献信息中心，承担着为教学科研提供文献资源保障的重要职能。在信息化时代背景下，图书馆每天产生大量的借阅数据，这些数据蕴含着读者的阅读偏好、图书流通规律等重要信息。如何有效采集、存储、分析和可视化展示这些数据，挖掘数据背后的价值，为图书馆管理决策提供科学依据，是本项目研究的核心问题。")

    add_heading2(doc, "1.1 研究背景与意义")
    add_body_text(doc, "高校图书馆是大学生获取知识、开展学术研究的重要场所。传统的图书馆管理主要依赖人工统计和经验判断，效率低下且难以全面把握馆藏资源的利用情况。随着图书馆管理系统的普及，借阅数据得以数字化记录，为数据分析提供了基础。然而，现有的图书馆管理系统往往只提供基础的查询功能，缺乏深度的数据分析和可视化展示能力。")
    add_body_text(doc, "本项目的研究意义主要体现在以下几个方面：第一，通过数据采集技术获取图书馆公开的借阅数据，构建本地数据仓库，为后续分析奠定数据基础；第二，运用数据分析方法挖掘借阅数据中的规律和趋势，帮助管理者了解读者需求；第三，采用现代前端技术构建可视化大屏，将分析结果以直观的图表形式呈现，提升数据的可读性和决策支持能力。")

    add_heading2(doc, "1.2 本文研究方法")
    add_body_text(doc, "本项目采用理论研究与系统开发相结合的研究方法。首先，通过文献调研了解国内外图书馆数据分析的研究现状和技术发展趋势；其次，分析江苏师范大学科文学院图书馆网站的数据结构，设计爬虫策略；然后，基于敏捷开发模式，迭代完成系统的需求分析、架构设计、编码实现和测试部署；最后，通过实际运行验证系统功能的完整性和可用性。")
    add_body_text(doc, "在技术选型上，本项目综合考虑开发效率、系统性能和可维护性，选用Python作为后端开发语言，React+TypeScript作为前端技术栈，SQLite作为轻量级数据库，ECharts作为数据可视化库。这些技术具有成熟稳定、社区活跃、学习资源丰富等优点，适合中小型数据分析项目的快速开发。")

    add_heading2(doc, "1.3 数据来源分析与可行性")
    add_body_text(doc, "本项目的数据来源于江苏师范大学科文学院图书馆书目检索系统（OPAC），网址为https://findkwxy.libsp.com。该系统基于超星图书馆平台建设，提供图书检索、馆藏查询等公开服务。通过分析网站结构，发现系统采用前后端分离架构，前端使用React框架，数据通过API接口获取。更重要的是，系统提供了getNearTenYearLoan和getLoanAnalysis等内部API接口，可以获取图书的真实借阅历史数据，包括近十年的年度借阅次数和读者类型分布，这为数据分析提供了可靠的数据基础。")
    add_body_text(doc, "可行性分析：技术可行性方面，Playwright作为微软开发的新一代自动化测试框架，支持现代Web应用的自动化操作，能够处理JavaScript动态渲染的页面，并且具有自动等待机制、多页面并行操作等优势；经济可行性方面，项目使用的技术栈均为开源软件，包括Python、FastAPI、React、SQLite等，无需额外的软件授权费用；操作可行性方面，系统采用B/S架构，用户只需浏览器即可访问，无需安装客户端软件，部署简单，维护方便。")

    add_heading2(doc, "1.4 本章小结")
    add_body_text(doc, "本章介绍了项目的研究背景、意义、方法和数据来源。随着大数据技术的发展，图书馆数据分析成为提升服务质量的重要手段。本项目旨在构建一个集数据采集、存储、分析、可视化于一体的图书馆借阅数据分析平台，为图书馆管理决策提供数据支持。")

    # ========== 第2章 相关理论与技术 ==========
    add_page_break(doc)
    add_heading1(doc, "2 相关理论与技术")

    add_heading2(doc, "2.1 网络爬虫技术")
    add_body_text(doc, "网络爬虫（Web Crawler）是一种按照一定规则自动抓取互联网信息的程序。爬虫技术是大数据采集的重要手段，广泛应用于搜索引擎、数据挖掘、舆情监控等领域。")

    add_heading3(doc, "2.1.1 Playwright框架")
    add_body_text(doc, "Playwright是由微软开发的开源自动化测试框架，支持Chromium、Firefox和WebKit三大浏览器引擎。与传统的Selenium相比，Playwright具有以下优势：自动等待机制减少了显式等待代码；支持多页面、多上下文并行操作；内置截图、录屏功能便于调试；API设计简洁直观；支持网络拦截和请求修改。本项目选用Playwright的Python版本进行数据爬取，通过async_playwright实现异步操作，显著提升了爬取效率。")

    add_heading3(doc, "2.1.2 异步爬虫与数据提取")
    add_body_text(doc, "传统的同步爬虫在等待网络响应时会阻塞程序执行，效率较低。Python的asyncio模块提供了异步编程支持，配合async/await语法可以实现高效的异步爬虫。Playwright原生支持异步操作，本项目采用异步模式提升数据采集效率。在数据提取方面，本项目采用JavaScript注入方式，通过page.evaluate()在浏览器环境中执行DOM查询脚本，相比XPath选择器更加灵活可靠。同时，通过监听网络请求，成功获取了图书馆系统的内部API接口数据，包括getNearTenYearLoan（近十年借阅数据）和getLoanAnalysis（读者类型分析）等接口，获取了真实的借阅历史记录。")

    add_heading2(doc, "2.2 后端技术")

    add_heading3(doc, "2.2.1 FastAPI框架")
    add_body_text(doc, "FastAPI是一个现代、快速的Python Web框架，基于Starlette和Pydantic构建。其主要特点包括：高性能，与NodeJS和Go相当；自动生成交互式API文档（Swagger UI和ReDoc）；原生支持异步请求处理；基于Python类型提示实现数据验证；支持CORS跨域配置。本项目使用FastAPI构建RESTful API服务，通过APIRouter实现模块化路由管理，包括dashboard（数据大屏）、books（图书管理）、prediction（预测分析）三个主要模块。")

    add_heading3(doc, "2.2.2 SQLite数据库")
    add_body_text(doc, "SQLite是一个轻量级的嵌入式关系数据库，无需独立的数据库服务器进程，数据存储在单个文件中。对于本项目这种数据量适中的应用场景，SQLite具有部署简单、零配置、跨平台等优势。本项目设计了books（图书基本信息）、book_holdings（馆藏信息）、borrow_history（借阅历史）、loan_analysis（借阅分析）等核心数据表，通过外键关联保证数据一致性。")

    add_heading2(doc, "2.3 前端技术")

    add_heading3(doc, "2.3.1 React框架与TypeScript")
    add_body_text(doc, "React是由Facebook开发的用于构建用户界面的JavaScript库，采用组件化开发模式和虚拟DOM技术，具有高效渲染、单向数据流、丰富的生态系统等特点。本项目使用React 18版本，结合TypeScript实现类型安全的前端开发。通过React Router实现单页应用的路由管理，包括Dashboard（数据大屏）、BookList（图书列表）、BookDetail（图书详情）、Prediction（借阅预测）等页面。使用React Hooks（useState、useEffect）管理组件状态和副作用，使用fetch API进行数据请求。")

    add_heading3(doc, "2.3.2 ECharts可视化库")
    add_body_text(doc, "ECharts是百度开源的数据可视化库，提供丰富的图表类型，包括折线图、柱状图、饼图、仪表盘、词云图等。其特点是配置灵活、交互丰富、性能优异、支持响应式布局。本项目封装了LineChart（折线图）、BarChart（柱状图）、PieChart（饼图）、GaugeChart（仪表盘）、WordCloudChart（词云图）等组件，通过props传递数据和配置，实现了图表的复用和定制化展示。")

    add_heading3(doc, "2.3.3 Vite构建工具")
    add_body_text(doc, "Vite是新一代前端构建工具，基于原生ES模块提供极速的开发服务器启动，使用Rollup进行生产环境打包。相比传统的Webpack，Vite显著提升了开发体验，具有热模块替换（HMR）速度快、按需编译、开箱即用等优势。本项目使用Vite作为构建工具，配置了TypeScript支持和CSS模块化。")

    add_heading2(doc, "2.4 本章小结")
    add_body_text(doc, "本章介绍了项目涉及的核心技术，包括Playwright爬虫框架、FastAPI后端框架、SQLite数据库、React前端框架和ECharts可视化库。这些技术共同构成了本项目的技术栈基础。")

    # ========== 第3章 项目需求分析与概要设计 ==========
    add_page_break(doc)
    add_heading1(doc, "3 项目需求分析与概要设计")

    add_heading2(doc, "3.1 需求分析")

    add_heading3(doc, "3.1.1 功能需求")
    add_body_text(doc, "通过与图书馆管理人员的沟通和对同类系统的调研，本项目确定以下功能需求：")
    add_body_text(doc, "（1）数据采集功能：能够自动爬取图书馆网站的图书信息和馆藏数据，支持多关键词搜索和分页采集。")
    add_body_text(doc, "（2）数据展示功能：提供可视化大屏，展示图书总量、借阅趋势、热门图书、分类分布等统计信息。")
    add_body_text(doc, "（3）图书查询功能：支持按书名、作者进行模糊搜索，提供分页浏览和详情查看。")
    add_body_text(doc, "（4）数据导出功能：支持将图书数据导出为CSV格式，便于进一步分析处理。")
    add_body_text(doc, "（5）借阅预测功能：基于历史数据预测未来借阅趋势，辅助图书采购决策。")

    add_heading3(doc, "3.1.2 非功能需求")
    add_body_text(doc, "（1）性能需求：系统响应时间应在3秒以内，支持同时10人以上访问。")
    add_body_text(doc, "（2）可用性需求：界面简洁直观，操作便捷，无需培训即可上手使用。")
    add_body_text(doc, "（3）可维护性需求：代码结构清晰，模块划分合理，便于后续扩展和维护。")

    add_heading2(doc, "3.2 系统架构设计")
    add_body_text(doc, "本系统采用前后端分离的B/S架构，分为三层：数据采集层、后端服务层和前端展示层。")
    add_body_text(doc, "数据采集层：使用Python Playwright框架开发的爬虫程序，负责从图书馆网站采集数据并存入SQLite数据库。爬虫采用异步模式，支持多关键词并行采集，具备翻页和异常处理机制。")
    add_body_text(doc, "后端服务层：基于FastAPI框架构建RESTful API，提供数据查询、统计分析、导出等接口。主要模块包括图书管理模块（/api/books）、统计分析模块（/api/stats）和预测模块（/api/prediction）。")
    add_body_text(doc, "前端展示层：使用React+TypeScript开发单页应用，包含数据大屏、图书列表、图书详情、借阅预测等页面。使用React Router实现页面路由，ECharts实现数据可视化。")

    add_heading2(doc, "3.3 数据库设计")
    add_body_text(doc, "数据库采用SQLite，设计了以下主要数据表：")
    add_body_text(doc, "（1）books表：存储图书基本信息，包括id（自增主键）、book_id（图书唯一标识）、title（书名）、author（作者）、publisher（出版社）、publish_year（出版年）、isbn、call_number（索书号）、category（分类）、summary（简介）、rating（评分）、rating_count（评分人数）、created_at（创建时间）等字段。")
    add_body_text(doc, "（2）book_holdings表：存储馆藏信息，包括id（自增主键）、book_id（外键关联books表）、barcode（条码）、call_number（索书号）、location（馆藏地）、loan_type（借阅类型）、status（状态，如在架、借出等）、due_date（应还日期）、collection_date（入藏日期）、created_at（创建时间）等字段。")
    add_body_text(doc, "（3）borrow_history表：存储借阅历史数据，包括id（自增主键）、book_id（外键）、year（年份）、borrow_count（借阅次数）、created_at（创建时间）等字段，通过book_id和year建立唯一约束，避免重复数据。该表数据来源于图书馆系统的getNearTenYearLoan API接口。")
    add_body_text(doc, "（4）loan_analysis表：存储借阅分析数据，包括id（自增主键）、book_id（外键）、reader_type（读者类型，如本科生、研究生、教师等）、borrow_count（借阅次数）、created_at（创建时间）等字段，通过book_id和reader_type建立唯一约束。该表数据来源于图书馆系统的getLoanAnalysis API接口。")

    add_heading2(doc, "3.4 本章小结")
    add_body_text(doc, "本章完成了系统的需求分析和概要设计。通过功能需求和非功能需求分析，明确了系统的建设目标；通过架构设计，确定了前后端分离的技术方案；通过数据库设计，规划了数据存储结构。")

    # ========== 第4章 详细设计与实现 ==========
    add_page_break(doc)
    add_heading1(doc, "4 详细设计与实现")

    add_heading2(doc, "4.1 爬虫模块实现")
    add_body_text(doc, "爬虫模块是系统的数据来源，采用Playwright框架实现自动化数据采集。")

    add_heading3(doc, "4.1.1 爬虫流程设计")
    add_body_text(doc, "爬虫的主要流程包括：（1）初始化Playwright浏览器（Chromium引擎）和SQLite数据库连接；（2）遍历预设的搜索关键词列表（包括计算机、Python、Java、文学、历史等15个关键词）；（3）通过首页搜索框输入关键词并按回车键触发搜索（URL参数方式已失效）；（4）设置每页显示50条记录（网站最大支持）；（5）解析搜索结果列表，提取图书基本信息；（6）访问图书详情页，获取完整信息和馆藏数据；（7）监听网络请求，拦截getNearTenYearLoan和getLoanAnalysis API接口，获取真实借阅历史数据；（8）将数据存入SQLite数据库，使用INSERT OR IGNORE避免重复；（9）处理分页，点击下一页按钮继续采集；（10）采集完成后关闭浏览器。")

    add_heading3(doc, "4.1.2 关键技术实现")
    add_body_text(doc, "数据提取采用JavaScript注入方式，通过page.evaluate()在浏览器环境中执行DOM查询脚本，相比XPath选择器更加灵活可靠。翻页机制通过定位'下一页'按钮并点击实现，设置适当的等待时间（2-3秒）确保页面加载完成。异常处理方面，对网络超时、元素定位失败、API请求失败等情况进行捕获，保证爬虫程序的稳定性。特别重要的是，通过page.on('response')监听网络响应，成功拦截了图书馆系统的内部API接口，获取了包含近十年借阅次数和读者类型分布的真实数据，大大提升了数据分析的准确性。")

    add_heading2(doc, "4.2 后端API实现")
    add_body_text(doc, "后端采用FastAPI框架，提供RESTful风格的API接口。")

    add_heading3(doc, "4.2.1 图书管理接口")
    add_body_text(doc, "GET /api/books：获取图书列表，支持分页（page、page_size参数，默认每页20条）、搜索（search参数，支持书名和作者模糊查询）和分类筛选（category参数）。返回数据包括总数、当前页码、总页数和图书列表。")
    add_body_text(doc, "GET /api/books/{book_id}：获取指定图书的详细信息，包括基本信息（书名、作者、出版社、ISBN等）和馆藏列表（条码、馆藏地、状态、应还日期等）。如果图书不存在，返回404错误。")
    add_body_text(doc, "GET /api/books/export/csv：导出图书数据为CSV文件，支持搜索参数过滤。返回CSV格式的文件流，包含图书ID、书名、作者、出版社、出版年、ISBN、分类、索书号等字段。")
    add_body_text(doc, "GET /api/categories：获取所有图书分类列表，用于前端分类筛选下拉框。")

    add_heading3(doc, "4.2.2 统计分析接口")
    add_body_text(doc, "GET /api/dashboard：获取数据大屏展示数据，包括统计概览（图书总数、借出数量、在架数量、利用率）、借阅趋势（按月统计）、热门图书排行（前10名）、分类分布（前8个分类）和关键词词云（从图书标题和摘要中提取，前20个关键词）。该接口整合了多个数据源，一次请求返回大屏所需的全部数据。")

    add_heading3(doc, "4.2.3 预测接口")
    add_body_text(doc, "GET /api/prediction/borrow-trend：获取借阅趋势预测数据。优先使用真实借阅历史数据（从borrow_history表获取），采用多项式回归（二次）算法预测未来3年的借阅量，并计算95%置信区间。如果真实数据不足，则使用Holt双参数指数平滑法结合季节性调整因子进行预测。返回数据包括历史数据、预测数据、趋势判断、置信度、预测方法和数据来源。")
    add_body_text(doc, "GET /api/prediction/popular-categories：预测热门分类趋势，基于当前分类分布和借阅统计，根据分类特点设置不同的增长率（技术类15%、文艺类5%、经管类10%等），预测下季度热门分类。")
    add_body_text(doc, "GET /api/prediction/reader-analysis：获取读者类型分析，从loan_analysis表获取读者类型分布数据，计算各类型读者的借阅占比。数据来源于图书馆真实借阅记录。")

    add_heading2(doc, "4.3 前端界面实现")

    add_heading3(doc, "4.3.1 数据大屏")
    add_body_text(doc, "数据大屏是系统的核心展示页面，采用深色主题和响应式布局设计。页面顶部显示系统标题'图书馆数据分析大屏'和当前时间（实时更新）；中部为统计卡片区域，使用StatCard组件展示图书总数、借出数量、在架数量、利用率等核心指标，每个卡片包含图标、数值和单位；下部为图表区域，采用Grid布局分为四个区域：左上为借阅趋势折线图（LineChart），展示近12个月的借阅趋势；右上为热门图书柱状图（BarChart），展示借阅次数前10的图书；左下为分类占比饼图（PieChart），展示前8个分类的占比；右下为关键词词云（WordCloudChart），展示从图书标题和摘要中提取的前20个关键词。所有图表采用ECharts实现，支持鼠标悬停提示、图例筛选等交互操作。页面每30秒自动刷新数据。")

    add_heading3(doc, "4.3.2 图书列表页")
    add_body_text(doc, "图书列表页提供图书的浏览、搜索和导出功能。页面顶部设有搜索框和分类筛选下拉框，支持按书名、作者进行模糊查询和按分类筛选；中部为图书表格，展示书名、作者、出版社、出版年、ISBN、分类等字段，表格支持排序；底部为分页控件，显示当前页码、总页数和总记录数，支持跳转到指定页。点击图书标题可跳转至详情页，点击导出按钮可下载CSV文件。表格采用条纹样式，提升可读性。")

    add_heading3(doc, "4.3.3 图书详情页")
    add_body_text(doc, "图书详情页展示单本图书的完整信息。页面顶部为返回按钮，方便用户返回列表页；左侧为图书封面图片（如果有）；右侧为基本信息卡片，包括书名、作者、出版社、出版年、ISBN、索书号、分类等字段；下方为内容简介区域，展示图书摘要；底部为馆藏信息表格，展示该书的所有馆藏副本，包括条码、索书号、馆藏地、借阅类型、状态（在架/借出）、应还日期等字段。状态字段使用不同颜色标识（绿色表示在架，红色表示借出），方便用户快速识别。")

    add_heading3(doc, "4.3.4 借阅预测页")
    add_body_text(doc, "借阅预测页展示基于历史数据的趋势预测结果。页面顶部为标题和说明文字；中部为组合折线图，使用不同颜色和线型区分历史数据（实线）和预测数据（虚线），并显示置信区间（阴影区域）；下方展示预测方法（多项式回归或指数平滑）、数据来源（真实借阅历史数据或模拟数据）、置信度和趋势判断（上升/下降/平稳）。图表支持缩放、数据点提示等交互功能。页面还包含热门分类预测和读者类型分析两个子模块，分别展示分类增长预测和读者类型分布。")

    add_heading2(doc, "4.4 系统集成与部署")

    add_heading3(doc, "4.4.1 本地开发部署")
    add_body_text(doc, "系统采用前后端分离架构，前端和后端独立部署。后端使用Uvicorn作为ASGI服务器，运行在8000端口，支持热重载和异步请求处理。前端使用Vite开发服务器，运行在3000端口，支持热模块替换。通过CORS中间件配置，允许前端跨域访问后端API。数据库文件存放在crawler目录下，后端通过相对路径访问。爬虫程序可以独立运行，也可以通过后端API触发。")

    add_heading3(doc, "4.4.2 Docker容器化部署")
    add_body_text(doc, "为了简化部署流程和保证环境一致性，系统提供了完整的Docker容器化部署方案。Docker是一种容器化技术，可以将应用程序及其依赖打包成一个独立的容器，实现'一次构建，到处运行'。")
    add_body_text(doc, "后端Dockerfile设计：后端容器基于python:3.12-slim镜像构建，使用uv包管理器安装Python依赖。主要步骤包括：（1）设置工作目录为/app；（2）安装系统依赖gcc等编译工具；（3）安装uv包管理器；（4）复制pyproject.toml和uv.lock文件并安装依赖；（5）复制应用代码；（6）暴露8000端口；（7）使用uvicorn启动FastAPI应用。")
    add_body_text(doc, "前端Dockerfile设计：前端容器采用多阶段构建（Multi-stage Build）优化镜像大小。第一阶段（builder）基于node:20-alpine镜像，执行npm ci安装依赖并运行npm run build构建生产版本；第二阶段基于nginx:alpine镜像，仅复制构建产物到Nginx的静态文件目录，大幅减小最终镜像体积。")
    add_body_text(doc, "Nginx配置：前端容器使用Nginx作为Web服务器和反向代理。配置文件实现了以下功能：（1）静态文件服务，支持SPA单页应用的路由（try_files指令）；（2）API反向代理，将/api路径的请求转发到后端容器（proxy_pass http://backend:8000）；（3）静态资源缓存优化，对JS、CSS、图片等资源设置1年缓存；（4）Gzip压缩，减少传输数据量，提升加载速度。")
    add_body_text(doc, "Docker Compose编排：使用docker-compose.yml文件编排多容器应用。定义了两个服务：backend（后端服务）和frontend（前端服务）。后端服务挂载SQLite数据库文件实现数据持久化，配置健康检查确保服务可用性；前端服务依赖后端服务，通过Docker网络（library-network）与后端通信。使用docker-compose up -d --build命令即可一键启动所有服务。")
    add_body_text(doc, "部署流程：（1）确保安装Docker和Docker Compose；（2）进入项目根目录；（3）执行docker-compose up -d --build构建并启动容器；（4）访问http://localhost查看前端页面，访问http://localhost:8000/docs查看API文档；（5）使用docker-compose logs -f查看日志；（6）使用docker-compose down停止服务。")

    add_heading2(doc, "4.5 本章小结")
    add_body_text(doc, "本章详细介绍了系统各模块的设计与实现，包括爬虫模块的数据采集流程和API拦截技术、后端API的接口设计和预测算法实现、前端页面的组件化开发和图表可视化、系统集成与部署方案。通过模块化设计和技术选型，保证了系统的可维护性、可扩展性和高性能。")

    # ========== 第5章 总结与展望 ==========
    add_page_break(doc)
    add_heading1(doc, "5 总结与展望")

    add_heading2(doc, "5.1 工作总结")
    add_body_text(doc, "本项目设计并实现了一个校园图书馆借阅数据分析平台，主要完成了以下工作：")
    add_body_text(doc, "（1）完成了数据采集模块的开发，基于Playwright框架实现了图书馆网站的自动化数据爬取，支持多关键词搜索、分页采集和异常处理。")
    add_body_text(doc, "（2）完成了后端服务的开发，基于FastAPI框架构建了RESTful API，实现了图书查询、统计分析、数据导出和借阅预测等功能。")
    add_body_text(doc, "（3）完成了前端界面的开发，基于React+TypeScript+ECharts构建了可视化大屏和管理页面，实现了数据的直观展示。")
    add_body_text(doc, "（4）完成了系统的集成测试，验证了各模块功能的正确性和系统的整体可用性。")

    add_heading2(doc, "5.2 技术亮点")
    add_body_text(doc, "本项目在以下方面进行了技术创新和优化：")
    add_body_text(doc, "（1）数据采集方面：通过Playwright的网络监听功能（page.on('response')），成功拦截了图书馆系统的内部API接口（getNearTenYearLoan、getLoanAnalysis），获取了图书的真实借阅历史数据，包括近十年的年度借阅次数和读者类型分布。这种方法突破了传统爬虫只能获取页面显示数据的局限，大大提升了数据分析的准确性和可信度。")
    add_body_text(doc, "（2）预测算法方面：采用了多种高级预测算法，包括多项式回归（二次）和Holt双参数指数平滑法。多项式回归通过最小二乘法求解系数，并计算R²评估拟合优度；指数平滑法通过level和trend两个参数捕捉数据的水平和趋势变化。同时结合学期周期的季节性调整因子（开学期1.2倍、假期0.5倍等），能够更准确地预测借阅趋势。计算了95%置信区间（基于历史数据标准差），为预测结果提供了可靠性评估。")
    add_body_text(doc, "（3）数据可视化方面：使用ECharts封装了多种图表组件（折线图、柱状图、饼图、仪表盘、词云图），支持响应式布局和交互操作。预测结果展示了历史数据、预测值和置信区间，并显示预测方法、数据来源和置信度，使分析结果更加透明可信。")
    add_body_text(doc, "（4）系统架构方面：采用前后端分离架构，后端使用FastAPI提供RESTful API，前端使用React+TypeScript构建单页应用，通过React Router实现路由管理。这种架构使得前后端可以独立开发、测试和部署，提高了开发效率和系统可维护性。")

    add_heading2(doc, "5.3 存在的不足")
    add_body_text(doc, "尽管进行了多方面优化，本项目仍存在以下可改进之处：")
    add_body_text(doc, "（1）系统未实现用户认证和权限管理功能，所有API接口都是公开的，安全性有待加强。未来可以引入JWT（JSON Web Token）认证机制，实现用户登录和权限控制。")
    add_body_text(doc, "（2）数据采集依赖网页爬虫和API拦截，当图书馆网站结构或API接口变化时需要相应调整爬虫代码。建议与图书馆管理系统深度对接，获取官方API接口，实现数据的稳定获取。")
    add_body_text(doc, "（3）预测模型虽然采用了多项式回归和指数平滑等算法，但对于极端情况（如疫情等突发事件导致的借阅量骤降）的预测能力有限。未来可以引入更复杂的时间序列模型（如ARIMA、LSTM）提升预测精度。")
    add_body_text(doc, "（4）系统缺少数据备份和恢复机制，SQLite数据库文件损坏可能导致数据丢失。建议增加定期备份功能和数据导入导出功能。")
    add_body_text(doc, "（5）前端界面在移动端的适配不够完善，部分图表在小屏幕设备上显示效果欠佳。建议优化响应式布局，或开发独立的移动端应用。")

    add_heading2(doc, "5.4 未来展望")
    add_body_text(doc, "针对上述不足，未来可以从以下方面进行改进：")
    add_body_text(doc, "（1）增加用户管理模块，实现基于JWT的身份认证和多角色权限控制（管理员、普通用户、访客等），满足不同用户的使用需求。可以使用FastAPI的依赖注入机制实现权限验证。")
    add_body_text(doc, "（2）引入深度学习算法，如LSTM（长短期记忆网络）时序预测模型，利用TensorFlow或PyTorch框架训练模型，进一步提升借阅趋势预测的精度。同时可以引入注意力机制，捕捉借阅数据中的长期依赖关系。")
    add_body_text(doc, "（3）开发移动端应用，使用React Native或Flutter框架构建跨平台移动应用，或者使用响应式设计优化现有Web应用在移动端的显示效果，方便用户随时随地查看数据分析结果。")
    add_body_text(doc, "（4）与图书馆管理系统深度对接，获取官方API接口或数据库访问权限，实现数据的实时同步和更新，避免爬虫失效的风险。可以使用消息队列（如RabbitMQ）实现数据的异步同步。")
    add_body_text(doc, "（5）增加更多数据分析功能，如读者画像分析（基于借阅历史推荐图书）、图书采购建议（基于借阅需求预测）、馆藏优化建议（基于利用率分析）等，为图书馆管理提供更全面的决策支持。")
    add_body_text(doc, "（6）引入数据可视化大屏的自定义配置功能，允许用户自定义图表类型、数据源、刷新频率等，满足不同场景的展示需求。可以使用拖拽式布局编辑器实现可视化配置。")

    # ========== 课程收获 ==========
    add_page_break(doc)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("课程收获")
    set_run_font(run, '黑体', 'Times New Roman', 16, bold=True)
    run.font.color.rgb = RGBColor(0, 51, 102)

    add_body_text(doc, "通过《云计算与大数据技术》课程的学习和本项目的开发实践，我获得了以下收获：")
    add_body_text(doc, "第一，深入理解了大数据处理的基本流程。从数据采集、存储、处理到可视化展示，每个环节都有其特定的技术方案和最佳实践。本项目让我亲身体验了完整的数据分析流程：使用Playwright爬虫采集数据、使用SQLite存储数据、使用FastAPI处理数据、使用React+ECharts展示数据，加深了对大数据技术栈的理解。")
    add_body_text(doc, "第二，掌握了多种实用的开发技术。包括Python异步编程（asyncio、async/await）、网络爬虫技术（Playwright框架、网络监听、API拦截）、后端开发技术（FastAPI框架、RESTful API设计、CORS配置）、前端开发技术（React+TypeScript、React Router、React Hooks）、数据可视化技术（ECharts图表封装、响应式布局）以及数据分析算法（多项式回归、指数平滑、季节性调整）。这些技术在实际工作中应用广泛，具有很高的实用价值。")
    add_body_text(doc, "第三，提升了解决实际问题的能力。在项目开发过程中，遇到了诸多技术难题：图书馆网站URL参数搜索失效，通过模拟用户操作解决；API接口被反爬，通过网络监听拦截解决；预测算法精度不足，通过引入多种算法和季节性调整解决；前端图表渲染性能问题，通过组件优化和数据缓存解决。通过查阅文档、搜索资料、阅读源码和反复调试，最终找到了解决方案。这个过程锻炼了我的问题分析和解决能力，也让我认识到技术学习是一个持续迭代的过程。")
    add_body_text(doc, "第四，培养了工程化思维。一个完整的软件项目不仅需要功能实现，还需要考虑代码规范（PEP 8、ESLint）、模块划分（前后端分离、组件化开发）、异常处理（try-except、错误提示）、性能优化（异步并发、数据缓存）、可维护性（代码注释、API文档）等方面。本项目让我认识到软件工程方法论的重要性，也让我养成了良好的编程习惯。")
    add_body_text(doc, "第五，体会到了技术服务于应用的理念。云计算和大数据技术的最终目的是解决实际问题、创造实际价值。本项目以图书馆管理为应用场景，将技术与业务相结合，通过数据分析为图书馆资源配置和服务优化提供决策支持。这种以问题为导向的学习方式让我受益匪浅，也让我认识到技术人员不仅要掌握技术，还要理解业务需求。")
    add_body_text(doc, "第六，增强了团队协作和项目管理能力。虽然本项目是个人完成，但在开发过程中使用了Git进行版本控制，使用Markdown编写文档，使用任务列表管理进度，这些都是团队协作的基础技能。未来在团队项目中，这些经验将帮助我更好地与他人协作。")
    add_body_text(doc, "总之，本课程和项目实践让我在理论知识和动手能力两方面都有了显著提升，不仅掌握了云计算和大数据的核心技术，还培养了工程化思维和问题解决能力，为今后从事大数据相关工作打下了坚实基础。")

    # 保存文档
    doc.save(output_path)
    print(f"✅ 报告已生成: {output_path}")
    return output_path


if __name__ == '__main__':
    generate_full_report(REPORT_CONTENT, 'course_report.docx')

