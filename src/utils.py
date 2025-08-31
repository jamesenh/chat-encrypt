# 工具函数
# 开发者: jamesenh
# 时间: 2025-08-31

import random
from typing import List, Dict

def shuffle_with_seed(text: str, seed: int) -> tuple[str, List[int]]:
    """使用种子值打乱文本，返回打乱后的文本和索引映射"""
    chars = list(text)
    indices = list(range(len(chars)))
    random.seed(seed)
    random.shuffle(indices)
    
    shuffled_chars = [''] * len(chars)
    for i, original_idx in enumerate(indices):
        shuffled_chars[i] = chars[original_idx]
    
    return ''.join(shuffled_chars), indices

def unshuffle_with_indices(shuffled_text: str, indices: List[int]) -> str:
    """根据索引映射还原文本顺序"""
    chars = list(shuffled_text)
    original_chars = [''] * len(chars)
    
    for i, original_idx in enumerate(indices):
        original_chars[original_idx] = chars[i]
    
    return ''.join(original_chars)

def is_chinese_char(char: str) -> bool:
    """判断是否为中文字符"""
    return '\u4e00' <= char <= '\u9fff'

def filter_chinese_text(text: str) -> str:
    """过滤出中文字符"""
    return ''.join(char for char in text if is_chinese_char(char))