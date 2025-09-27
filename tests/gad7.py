"""
GAD-7 广泛性焦虑障碍量表
这是世界卫生组织推荐的焦虑症筛查工具
"""

from tests import BaseTest

class GAD7Test(BaseTest):
    """GAD-7 广泛性焦虑障碍量表"""
    
    def __init__(self):
        name = "GAD-7"
        description = "广泛性焦虑障碍量表 - 评估焦虑症状严重程度"
        
        questions = [
            "1. 感到紧张、焦虑或心烦意乱",
            "2. 无法停止或控制担忧",
            "3. 对各种事情过度担忧",
            "4. 很难放松",
            "5. 由于不安而无法静坐",
            "6. 变得容易烦恼或易怒",
            "7. 感到害怕，好像会发生可怕的事情"
        ]
        
        options = [
            "完全没有",      # 0分
            "有几天",        # 1分
            "一半以上时间",   # 2分
            "几乎每天"       # 3分
        ]
        
        scoring_ranges = [
            {
                "min": 0, "max": 4,
                "level": "轻微焦虑",
                "color": (100, 200, 100),  # 绿色
                "description": "您的焦虑水平很低，这是正常的。",
                "advice": "继续保持健康的生活方式，适当运动和放松。如有需要，可以尝试本工具箱中的放松技巧。"
            },
            {
                "min": 5, "max": 9,
                "level": "轻度焦虑",
                "color": (250, 200, 100),  # 黄色
                "description": "您可能正在经历轻度的焦虑症状。",
                "advice": "建议学习一些压力管理技巧，如深呼吸、冥想等。保持规律作息，适量运动。如果症状持续，建议咨询专业人士。"
            },
            {
                "min": 10, "max": 14,
                "level": "中度焦虑",
                "color": (255, 165, 0),    # 橙色
                "description": "您正在经历中度的焦虑症状，这可能影响您的日常生活。",
                "advice": "强烈建议寻求专业心理健康服务。同时，尝试放松技巧，保持社交联系，避免过度使用咖啡因和酒精。"
            },
            {
                "min": 15, "max": 21,
                "level": "重度焦虑",
                "color": (220, 100, 100),  # 红色
                "description": "您正在经历严重的焦虑症状，这严重影响了您的日常功能。",
                "advice": "请立即寻求专业医疗帮助。焦虑症是可以治疗的，专业的心理治疗和/或药物治疗可以显著改善症状。"
            }
        ]
        
        super().__init__(name, description, questions, options, scoring_ranges)
    
    def get_detailed_info(self):
        """获取GAD-7的详细信息"""
        return {
            "full_name": "Generalized Anxiety Disorder 7-item Scale",
            "developer": "Spitzer, Kroenke, Williams, & Löwe (2006)",
            "purpose": "筛查广泛性焦虑障碍，评估焦虑症状的严重程度",
            "time_frame": "过去两周内",
            "validity": "经过大量临床验证，是国际公认的焦虑症筛查工具",
            "note": "此量表不能替代专业诊断，仅用于初步筛查"
        }