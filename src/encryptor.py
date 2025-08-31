# 核心加密算法类
# 开发者: jamesenh
# 时间: 2025-08-31

import hashlib
import random
from typing import Tuple, List, Optional
from .mapping import ChineseCharMapper
from .utils import shuffle_with_seed, unshuffle_with_indices, is_chinese_char

class TextObfuscator:
    """文本混淆加密器"""
    
    def __init__(self, mapper_seed: int = 42):
        """
        初始化加密器
        Args:
            mapper_seed: 字符映射器的随机种子
        """
        self.mapper = ChineseCharMapper(mapper_seed)
        
    def _generate_password_seed(self, password: str) -> int:
        """从密码生成随机种子"""
        hash_obj = hashlib.sha256(password.encode('utf-8'))
        return int(hash_obj.hexdigest()[:8], 16)
    
    def _add_padding_chars(self, text: str, seed: int) -> str:
        """在文本中随机插入填充字符（暂时不使用）"""
        # 暂时禁用填充功能以简化调试
        return text
    
    def _remove_padding_chars(self, text: str, seed: int) -> str:
        """移除填充字符（暂时不使用）"""
        # 暂时禁用填充功能以简化调试
        return text
    
    def encrypt(self, plaintext: str, password: str) -> str:
        """
        加密文本
        Args:
            plaintext: 要加密的明文
            password: 加密密码
        Returns:
            加密后的文本
        """
        if not plaintext.strip():
            return plaintext
        
        # 生成密码种子
        password_seed = self._generate_password_seed(password)
        
        # 步骤1: 字符映射加密
        encrypted_chars = []
        for char in plaintext:
            if self.mapper.is_supported(char):
                encrypted_chars.append(self.mapper.encrypt_char(char))
            else:
                encrypted_chars.append(char)
        
        step1_result = ''.join(encrypted_chars)
        
        # 步骤2: 位置置换
        if len(step1_result) > 1:
            shuffled_text, shuffle_indices = shuffle_with_seed(step1_result, password_seed)
        else:
            shuffled_text = step1_result
            shuffle_indices = [0]
        
        # 步骤3: 添加填充字符
        final_result = self._add_padding_chars(shuffled_text, password_seed + 1)
        
        return final_result
    
    def decrypt(self, ciphertext: str, password: str) -> str:
        """
        解密文本
        Args:
            ciphertext: 要解密的密文
            password: 解密密码
        Returns:
            解密后的文本
        """
        if not ciphertext.strip():
            return ciphertext
        
        # 生成密码种子
        password_seed = self._generate_password_seed(password)
        
        # 步骤1: 移除填充字符
        step1_result = self._remove_padding_chars(ciphertext, password_seed + 1)
        
        # 步骤2: 还原位置置换
        if len(step1_result) > 1:
            # 需要用原始长度创建一个虚拟文本来生成正确的索引
            dummy_text = 'x' * len(step1_result)  # 创建与密文等长的虚拟文本
            _, shuffle_indices = shuffle_with_seed(dummy_text, password_seed)
            unshuffled_text = unshuffle_with_indices(step1_result, shuffle_indices)
        else:
            unshuffled_text = step1_result
        
        # 步骤3: 字符映射解密
        decrypted_chars = []
        for char in unshuffled_text:
            if char in self.mapper.encrypted_to_char:
                decrypted_chars.append(self.mapper.decrypt_char(char))
            else:
                decrypted_chars.append(char)
        
        return ''.join(decrypted_chars)
    
    def test_encryption(self, text: str, password: str) -> bool:
        """
        测试加密解密是否正确
        Args:
            text: 测试文本
            password: 测试密码
        Returns:
            True如果加密解密正确，False否则
        """
        try:
            encrypted = self.encrypt(text, password)
            decrypted = self.decrypt(encrypted, password)
            return text == decrypted
        except Exception:
            return False
    
    def get_encryption_info(self, text: str) -> dict:
        """
        获取文本加密信息
        Args:
            text: 要分析的文本
        Returns:
            包含支持字符数、不支持字符等信息的字典
        """
        supported_chars = 0
        unsupported_chars = 0
        chinese_chars = 0
        
        for char in text:
            if is_chinese_char(char):
                chinese_chars += 1
                if self.mapper.is_supported(char):
                    supported_chars += 1
                else:
                    unsupported_chars += 1
        
        return {
            'total_chars': len(text),
            'chinese_chars': chinese_chars,
            'supported_chars': supported_chars,
            'unsupported_chars': unsupported_chars,
            'support_rate': supported_chars / chinese_chars if chinese_chars > 0 else 0
        }