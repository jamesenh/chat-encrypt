# 中文字符映射表
# 开发者: jamesenh
# 时间: 2025-08-31

from typing import Dict, List
import random

class ChineseCharMapper:
    """中文字符映射器，用于加密和解密"""
    
    def __init__(self, seed: int = 42):
        """
        初始化映射器
        Args:
            seed: 随机种子，确保映射关系的一致性
        """
        self.seed = seed
        random.seed(seed)
        
        # 常用中文字符（输入字符集）
        self.source_chars = [
            '的', '一', '是', '在', '不', '了', '有', '和', '人', '这',
            '中', '大', '为', '上', '个', '国', '我', '以', '要', '他',
            '时', '来', '用', '们', '生', '到', '作', '地', '于', '出',
            '就', '分', '对', '成', '会', '可', '主', '发', '年', '动',
            '同', '工', '也', '能', '下', '过', '子', '说', '产', '种',
            '面', '而', '方', '后', '多', '定', '行', '学', '法', '所',
            '民', '得', '经', '十', '三', '之', '进', '着', '等', '部',
            '度', '家', '电', '力', '里', '如', '水', '化', '高', '自',
            '二', '理', '起', '小', '物', '现', '实', '加', '量', '都',
            '两', '体', '制', '机', '当', '使', '点', '从', '业', '本',
            '去', '把', '性', '好', '应', '开', '它', '合', '还', '因',
            '由', '其', '些', '然', '前', '外', '天', '政', '四', '日',
            '那', '社', '义', '事', '平', '形', '相', '全', '表', '间',
            '样', '与', '关', '各', '重', '新', '线', '内', '数', '正',
            '心', '反', '你', '明', '看', '原', '又', '么', '利', '比',
            '或', '但', '质', '气', '第', '向', '道', '命', '此', '变',
            '条', '只', '没', '结', '解', '问', '意', '建', '月', '公',
            '无', '系', '军', '很', '情', '者', '最', '立', '代', '想',
            '已', '通', '并', '提', '直', '题', ' 口', '长', '据', '先'
        ]
        
        # 映射目标字符（与源字符无冲突的中文字符）
        # 首先过滤掉与源字符冲突的字符
        raw_target_chars = [
            '春', '夏', '秋', '冬', '风', '雨', '雪', '雷', '云', '星',
            '阳', '光', '火', '土', '木', '金', '山', '海', '河', '湖',
            '花', '草', '树', '林', '鸟', '鱼', '虫', '龙', '凤', '虎',
            '马', '牛', '羊', '猪', '狗', '猫', '象', '猴', '鹤', '鸽',
            '燕', '鹰', '蝶', '蜂', '蚂', '蟻', '蛇', '兔', '鹿', '熊',
            '狼', '狐', '鼠', '蛙', '龟', '鲤', '鲸', '鲨', '梅', '兰',
            '竹', '菊', '荷', '桂', '柳', '松', '柏', '槐', '桃', '杏',
            '梨', '苹', '橘', '柠', '葡', '瓜', '豆', '薯', '米', '麦',
            '玉', '棉', '麻', '丝', '毛', '皮', '革', '布', '纸', '笔',
            '墨', '砚', '琴', '棋', '书', '画', '诗', '词', '歌', '舞',
            '戏', '剧', '影', '声', '音', '乐', '曲', '调', '色', '红',
            '黄', '蓝', '绿', '紫', '黑', '白', '灰', '褐', '圆', '角',
            '粗', '细', '厚', '薄', '轻', '快', '慢', '甜', '酸', '苦',
            '辣', '咸', '香', '臭', '美', '丑', '善', '恶', '暗', '冷',
            '热', '温', '凉', '干', '湿', '净', '脏', '满', '空', '远',
            '近', '深', '浅', '宽', '窄', '弯', '尖', '扁', '软', '硬',
            '滑', '嫩', '老', '熟', '鲜', '陈', '青', '银', '铜', '铁',
            '钢', '玻', '石', '珠', '宝', '玉', '晶', '钻', '珍', '贵',
            '富', '穷', '贫', '廉', '贤', '愚', '智', '慧', '勇', '怯',
            '强', '弱', '胜', '败', '荣', '辱', '誉', '毁', '功', '过'
        ]
        
        # 过滤掉与源字符冲突的字符
        source_set = set(self.source_chars)
        self.target_chars = []
        seen = set()
        
        for char in raw_target_chars:
            if char not in source_set and char not in seen:
                self.target_chars.append(char)
                seen.add(char)
        
        # 确保两个字符集长度相同
        if len(self.source_chars) > len(self.target_chars):
            # 如果源字符集更大，重复目标字符集
            multiplier = (len(self.source_chars) // len(self.target_chars)) + 1
            extended_targets = (self.target_chars * multiplier)[:len(self.source_chars)]
            self.target_chars = extended_targets
        elif len(self.target_chars) > len(self.source_chars):
            # 如果目标字符集更大，截取前n个
            self.target_chars = self.target_chars[:len(self.source_chars)]
        
        # 打乱目标字符顺序，创建映射关系
        shuffled_targets = self.target_chars.copy()
        random.shuffle(shuffled_targets)
        
        # 创建双向映射
        self.char_to_encrypted = dict(zip(self.source_chars, shuffled_targets))
        self.encrypted_to_char = dict(zip(shuffled_targets, self.source_chars))
        
        # 添加标点符号和数字的映射
        punctuation_mapping = {
            '。': '，', '，': '。', '？': '！', '！': '？',
            '：': '；', '；': '：', '"': "'", "'": '"',
            '（': '【', '）': '】', '【': '（', '】': '）', 
            '、': '·', '·': '、'
        }
        
        number_mapping = {
            '0': '零', '1': '一', '2': '二', '3': '三', '4': '四',
            '5': '五', '6': '六', '7': '七', '8': '八', '9': '九'
        }
        
        # 合并所有映射，避免冲突
        for k, v in punctuation_mapping.items():
            # 只添加不冲突的映射
            if v not in self.encrypted_to_char:
                self.char_to_encrypted[k] = v
                self.encrypted_to_char[v] = k
        
        for k, v in number_mapping.items():
            # 只添加不冲突的映射
            if v not in self.encrypted_to_char:
                self.char_to_encrypted[k] = v
                self.encrypted_to_char[v] = k
    
    def encrypt_char(self, char: str) -> str:
        """加密单个字符"""
        return self.char_to_encrypted.get(char, char)
    
    def decrypt_char(self, encrypted_char: str) -> str:
        """解密单个字符"""
        return self.encrypted_to_char.get(encrypted_char, encrypted_char)
    
    def get_supported_chars(self) -> List[str]:
        """获取支持的字符列表"""
        return list(self.char_to_encrypted.keys())
    
    def is_supported(self, char: str) -> bool:
        """检查字符是否支持加密"""
        return char in self.char_to_encrypted