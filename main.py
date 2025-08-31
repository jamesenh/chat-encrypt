# 中文聊天文字混淆加密工具 - 命令行界面
# 开发者: jamesenh
# 时间: 2025-08-31

import sys
import argparse
import getpass
from src.encryptor import TextObfuscator

def main():
    parser = argparse.ArgumentParser(
        description='中文聊天文字混淆加密工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python main.py -e "你好世界"              # 交互式加密
  python main.py -d "春风化雨时光"           # 交互式解密
  python main.py -e "你好世界" -p mypass      # 使用指定密码加密
  python main.py --test "测试文本"            # 测试加密解密
  python main.py --info "你好世界"            # 显示文本信息
        """
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-e', '--encrypt', 
                      help='要加密的文本')
    group.add_argument('-d', '--decrypt', 
                      help='要解密的文本')
    group.add_argument('--test', 
                      help='测试指定文本的加密解密')
    group.add_argument('--info', 
                      help='显示文本的加密信息')
    
    parser.add_argument('-p', '--password',
                       help='加密/解密密码（如果不提供，将交互式输入）')
    parser.add_argument('--seed', type=int, default=42,
                       help='字符映射种子（默认: 42）')
    
    args = parser.parse_args()
    
    # 初始化加密器
    try:
        obfuscator = TextObfuscator(args.seed)
    except Exception as e:
        print(f"初始化加密器失败: {e}")
        return 1
    
    # 处理不需要密码的操作
    if args.info:
        info = obfuscator.get_encryption_info(args.info)
        print(f"\n文本信息:")
        print(f"总字符数: {info['total_chars']}")
        print(f"中文字符数: {info['chinese_chars']}")
        print(f"支持加密字符数: {info['supported_chars']}")
        print(f"不支持字符数: {info['unsupported_chars']}")
        print(f"支持率: {info['support_rate']:.1%}")
        return 0
    
    # 获取密码
    if args.password:
        password = args.password
    else:
        try:
            if args.encrypt:
                password = getpass.getpass("请输入加密密码: ")
            elif args.decrypt:
                password = getpass.getpass("请输入解密密码: ")
            elif args.test:
                password = getpass.getpass("请输入测试密码: ")
        except KeyboardInterrupt:
            print("\n操作已取消")
            return 1
    
    if not password.strip():
        print("密码不能为空")
        return 1
    
    try:
        if args.encrypt:
            print(f"\n原文: {args.encrypt}")
            encrypted = obfuscator.encrypt(args.encrypt, password)
            print(f"加密后: {encrypted}")
            
            # 显示加密信息
            info = obfuscator.get_encryption_info(args.encrypt)
            if info['unsupported_chars'] > 0:
                print(f"\n注意: 有 {info['unsupported_chars']} 个字符不支持加密，将保持原样")
        
        elif args.decrypt:
            print(f"\n密文: {args.decrypt}")
            decrypted = obfuscator.decrypt(args.decrypt, password)
            print(f"解密后: {decrypted}")
        
        elif args.test:
            print(f"\n测试文本: {args.test}")
            
            # 执行加密
            encrypted = obfuscator.encrypt(args.test, password)
            print(f"加密结果: {encrypted}")
            
            # 执行解密
            decrypted = obfuscator.decrypt(encrypted, password)
            print(f"解密结果: {decrypted}")
            
            # 验证结果
            success = (args.test == decrypted)
            print(f"测试结果: {'成功' if success else '失败'}")
            
            if not success:
                print(f"原文: {repr(args.test)}")
                print(f"解密: {repr(decrypted)}")
                return 1
            
            # 显示信息
            info = obfuscator.get_encryption_info(args.test)
            print(f"\n加密信息:")
            print(f"支持率: {info['support_rate']:.1%} ({info['supported_chars']}/{info['chinese_chars']})")
    
    except Exception as e:
        print(f"操作失败: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
