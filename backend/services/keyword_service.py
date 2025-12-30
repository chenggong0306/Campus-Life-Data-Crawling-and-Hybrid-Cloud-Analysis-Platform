import jieba
from collections import Counter
from typing import List

# 停用词
STOP_WORDS = {
    '的', '了', '和', '是', '在', '有', '与', '及', '等', '为', '中', '对',
    '年', '月', '日', '版', '第', '上', '下', '卷', '册', '本', '书',
    '出版', '出版社', '作者', '编著', '主编', '著', '编', '译',
    '内容', '简介', '介绍', '包括', '通过', '进行', '使用', '方法',
    '一', '二', '三', '四', '五', '六', '七', '八', '九', '十',
    '个', '种', '些', '这', '那', '其', '它', '他', '她', '我', '你',
    '可以', '能够', '并且', '但是', '因此', '所以', '如果', '或者',
    '以及', '不仅', '而且', '从而', '关于', '对于', '根据', '按照',
}


def extract_keywords(texts: List[str], top_n: int = 20) -> List[dict]:
    """从文本列表中提取关键词"""
    if not texts:
        return []
    
    # 合并所有文本
    all_text = ' '.join(texts)
    
    # jieba分词
    words = jieba.cut(all_text)
    
    # 过滤停用词和短词
    filtered_words = [
        word.strip() for word in words
        if len(word.strip()) >= 2 
        and word.strip() not in STOP_WORDS
        and not word.strip().isdigit()
    ]
    
    # 统计词频
    word_counts = Counter(filtered_words)
    
    # 返回TOP N
    return [
        {"word": word, "count": count}
        for word, count in word_counts.most_common(top_n)
    ]

