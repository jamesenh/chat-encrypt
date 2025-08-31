# 单元测试
# 开发者: jamesenh
# 时间: 2025-08-31

import unittest
import sys
import os

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.encryptor import TextObfuscator
from src.mapping import ChineseCharMapper
from src.utils import shuffle_with_seed, unshuffle_with_indices, is_chinese_char, filter_chinese_text

class TestChineseCharMapper(unittest.TestCase):
    """测试中文字符映射器"""
    
    def setUp(self):
        self.mapper = ChineseCharMapper(seed=42)
    
    def test_mapper_initialization(self):
        """测试映射器初始化"""
        self.assertIsInstance(self.mapper.char_to_encrypted, dict)
        self.assertIsInstance(self.mapper.encrypted_to_char, dict)
        self.assertTrue(len(self.mapper.char_to_encrypted) > 0)
    
    def test_encrypt_decrypt_char(self):
        """测试字符加密解密"""
        test_char = '的'
        if self.mapper.is_supported(test_char):
            encrypted = self.mapper.encrypt_char(test_char)
            decrypted = self.mapper.decrypt_char(encrypted)
            self.assertEqual(test_char, decrypted)
    
    def test_unsupported_char(self):
        """测试不支持的字符"""
        unsupported_char = 'A'
        encrypted = self.mapper.encrypt_char(unsupported_char)
        decrypted = self.mapper.decrypt_char(encrypted)
        self.assertEqual(unsupported_char, encrypted)
        self.assertEqual(unsupported_char, decrypted)
    
    def test_punctuation_mapping(self):
        """测试标点符号映射"""
        test_punct = '。'
        encrypted = self.mapper.encrypt_char(test_punct)
        decrypted = self.mapper.decrypt_char(encrypted)
        self.assertEqual(test_punct, decrypted)

class TestUtils(unittest.TestCase):
    """测试工具函数"""
    
    def test_is_chinese_char(self):
        """测试中文字符判断"""
        self.assertTrue(is_chinese_char('中'))
        self.assertTrue(is_chinese_char('文'))
        self.assertFalse(is_chinese_char('A'))
        self.assertFalse(is_chinese_char('1'))
        self.assertFalse(is_chinese_char('。'))
    
    def test_filter_chinese_text(self):
        """测试中文文本过滤"""
        text = "Hello世界123中文test"
        result = filter_chinese_text(text)
        self.assertEqual(result, "世界中文")
    
    def test_shuffle_unshuffle(self):
        """测试文本打乱和还原"""
        text = "你好世界"
        shuffled, indices = shuffle_with_seed(text, 42)
        unshuffled = unshuffle_with_indices(shuffled, indices)
        self.assertEqual(text, unshuffled)
    
    def test_empty_text_shuffle(self):
        """测试空文本打乱"""
        text = ""
        shuffled, indices = shuffle_with_seed(text, 42)
        self.assertEqual(shuffled, "")
        self.assertEqual(indices, [])

class TestTextObfuscator(unittest.TestCase):
    """测试文本混淆加密器"""
    
    def setUp(self):
        self.obfuscator = TextObfuscator(mapper_seed=42)
    
    def test_encrypt_decrypt_basic(self):
        """测试基本加密解密"""
        test_cases = [
            "你好",
            "你好世界",
            "这是一个测试",
            "中文加密测试文本",
        ]
        
        password = "test_password"
        for text in test_cases:
            with self.subTest(text=text):
                encrypted = self.obfuscator.encrypt(text, password)
                decrypted = self.obfuscator.decrypt(encrypted, password)
                self.assertEqual(text, decrypted, f"Failed for text: {text}")
    
    def test_different_passwords(self):
        """测试不同密码产生不同结果"""
        text = "测试文本"
        password1 = "pass1"
        password2 = "pass2"
        
        encrypted1 = self.obfuscator.encrypt(text, password1)
        encrypted2 = self.obfuscator.encrypt(text, password2)
        
        # 不同密码应该产生不同的加密结果
        self.assertNotEqual(encrypted1, encrypted2)
        
        # 用错误密码解密应该得到不同结果
        wrong_decrypt = self.obfuscator.decrypt(encrypted1, password2)
        self.assertNotEqual(text, wrong_decrypt)
    
    def test_empty_text(self):
        """测试空文本"""
        password = "test"
        
        # 空字符串
        result = self.obfuscator.encrypt("", password)
        self.assertEqual(result, "")
        
        # 只有空格
        result = self.obfuscator.encrypt("   ", password)
        decrypted = self.obfuscator.decrypt(result, password)
        self.assertEqual("   ", decrypted)
    
    def test_mixed_content(self):
        """测试混合内容"""
        text = "你好World123！"
        password = "test"
        
        encrypted = self.obfuscator.encrypt(text, password)
        decrypted = self.obfuscator.decrypt(encrypted, password)
        self.assertEqual(text, decrypted)
    
    def test_long_text(self):
        """测试长文本"""
        text = "这是一段很长的中文文本，用来测试加密算法在处理长文本时的性能和正确性。" * 10
        password = "long_test"
        
        encrypted = self.obfuscator.encrypt(text, password)
        decrypted = self.obfuscator.decrypt(encrypted, password)
        self.assertEqual(text, decrypted)
    
    def test_special_characters(self):
        """测试特殊字符"""
        text = "测试：！@#$%^&*()_+{}|:<>?[]\\;'\",./"
        password = "special"
        
        encrypted = self.obfuscator.encrypt(text, password)
        decrypted = self.obfuscator.decrypt(encrypted, password)
        self.assertEqual(text, decrypted)
    
    def test_test_encryption_method(self):
        """测试加密测试方法"""
        text = "测试文本"
        password = "test"
        
        # 正确的测试应该返回True
        result = self.obfuscator.test_encryption(text, password)
        self.assertTrue(result)
    
    def test_get_encryption_info(self):
        """测试加密信息获取"""
        text = "你好World123"
        info = self.obfuscator.get_encryption_info(text)
        
        self.assertIsInstance(info, dict)
        self.assertIn('total_chars', info)
        self.assertIn('chinese_chars', info)
        self.assertIn('supported_chars', info)
        self.assertIn('unsupported_chars', info)
        self.assertIn('support_rate', info)
        
        # 验证基本统计
        self.assertEqual(info['total_chars'], len(text))
        self.assertEqual(info['chinese_chars'], 2)  # '你好'
    
    def test_consistency_with_same_seed(self):
        """测试相同种子的一致性"""
        obfuscator1 = TextObfuscator(mapper_seed=42)
        obfuscator2 = TextObfuscator(mapper_seed=42)
        
        text = "测试一致性"
        password = "test"
        
        encrypted1 = obfuscator1.encrypt(text, password)
        encrypted2 = obfuscator2.encrypt(text, password)
        
        self.assertEqual(encrypted1, encrypted2)
    
    def test_different_seeds(self):
        """测试不同种子产生不同映射"""
        obfuscator1 = TextObfuscator(mapper_seed=42)
        obfuscator2 = TextObfuscator(mapper_seed=123)
        
        text = "测试种子"
        password = "test"
        
        encrypted1 = obfuscator1.encrypt(text, password)
        encrypted2 = obfuscator2.encrypt(text, password)
        
        # 不同种子应该产生不同的加密结果
        self.assertNotEqual(encrypted1, encrypted2)

if __name__ == '__main__':
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加测试用例
    suite.addTests(loader.loadTestsFromTestCase(TestChineseCharMapper))
    suite.addTests(loader.loadTestsFromTestCase(TestUtils))
    suite.addTests(loader.loadTestsFromTestCase(TestTextObfuscator))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 输出结果统计
    print(f"\n测试总结:")
    print(f"运行测试数: {result.testsRun}")
    print(f"失败数: {len(result.failures)}")
    print(f"错误数: {len(result.errors)}")
    
    if result.failures:
        print("\n失败的测试:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")
    
    if result.errors:
        print("\n错误的测试:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")
    
    # 如果有失败或错误，退出码为1
    exit(0 if result.wasSuccessful() else 1)