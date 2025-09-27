"""
心理测试模块
包含GAD-7、PHQ-9、DASS-21等标准心理测试量表
"""

class BaseTest:
    """测试基类"""
    def __init__(self, name, description, questions, options, scoring_ranges):
        self.name = name
        self.description = description
        self.questions = questions
        self.options = options
        self.scoring_ranges = scoring_ranges
    
    def calculate_score(self, answers):
        """计算总分"""
        return sum(answers)
    
    def interpret_score(self, score):
        """解释分数"""
        for range_info in self.scoring_ranges:
            if range_info["min"] <= score <= range_info["max"]:
                return range_info
        return self.scoring_ranges[-1]  # 默认返回最高级别
    
    def get_advice(self, interpretation):
        """获取建议"""
        return interpretation.get("advice", "请咨询专业医疗人员获取更多建议。")

# 延迟导入避免循环依赖
def get_test_by_name(test_name):
    """根据名称获取测试对象"""
    from .gad7 import GAD7Test
    from .phq9 import PHQ9Test
    from .dass21 import DASS21Test
    
    tests = {
        "GAD7": GAD7Test(),
        "PHQ9": PHQ9Test(),
        "DASS21": DASS21Test()
    }
    return tests.get(test_name)

def get_all_tests():
    """获取所有可用的测试"""
    from .gad7 import GAD7Test
    from .phq9 import PHQ9Test
    from .dass21 import DASS21Test
    
    return {
        "GAD7": GAD7Test(),
        "PHQ9": PHQ9Test(),
        "DASS21": DASS21Test()
    }