"""
DASS-21 抑郁焦虑压力量表
评估抑郁、焦虑、压力三个维度的心理状态
"""

from tests import BaseTest

class DASS21Test(BaseTest):
    """DASS-21 抑郁焦虑压力量表"""
    
    def __init__(self):
        name = "DASS-21"
        description = "抑郁焦虑压力量表-21 - 综合评估心理健康状态"
        
        questions = [
            # 压力维度 (S) - 题目: 1, 6, 8, 11, 12, 14, 18
            "1. 我发现很难让自己冷静下来",
            "2. 我感到口干舌燥",  # 焦虑
            "3. 我似乎无法体验到任何积极的感受",  # 抑郁
            "4. 我呼吸困难（例如，过度换气，没有体力活动时气喘吁吁）",  # 焦虑
            "5. 我发现很难主动去做事情",  # 抑郁
            "6. 我倾向于对事情反应过度",  # 压力
            "7. 我有颤抖的感觉（例如，手抖）",  # 焦虑
            "8. 我觉得我消耗了很多神经能量",  # 压力
            "9. 我担心可能让我恐慌和出丑的情况",  # 焦虑
            "10. 我觉得我没有什么可期待的",  # 抑郁
            "11. 我发现自己很容易激动",  # 压力
            "12. 我发现很难放松",  # 压力
            "13. 我感到沮丧和忧郁",  # 抑郁
            "14. 我对任何延误我正在做的事情的事物都不能容忍",  # 压力
            "15. 我感到快要恐慌了",  # 焦虑
            "16. 我无法对任何事情产生热情",  # 抑郁
            "17. 我觉得自己作为一个人没有多大价值",  # 抑郁
            "18. 我发现我相当容易被触怒",  # 压力
            "19. 我意识到我心脏的活动在没有体力劳动的情况下（例如，心率增加，心跳不规律）",  # 焦虑
            "20. 我无缘无故地感到害怕",  # 焦虑
            "21. 我觉得生活毫无意义"  # 抑郁
        ]
        
        options = [
            "完全不符合",    # 0分
            "有时符合",      # 1分
            "经常符合",      # 2分
            "总是符合"       # 3分
        ]
        
        # DASS-21的评分需要乘以2来对应DASS-42的标准
        scoring_ranges = [
            {
                "min": 0, "max": 20,
                "level": "正常范围",
                "color": (100, 200, 100),  # 绿色
                "description": "您的心理状态在正常范围内。",
                "advice": "继续保持良好的心理健康习惯，如规律运动、充足睡眠和健康的社交关系。"
            },
            {
                "min": 21, "max": 40,
                "level": "轻度困扰",
                "color": (250, 200, 100),  # 黄色
                "description": "您可能正在经历轻度的心理困扰。",
                "advice": "建议学习一些压力管理和情绪调节技巧。保持规律作息，适当运动。如果症状持续，可考虑寻求专业建议。"
            },
            {
                "min": 41, "max": 60,
                "level": "中度困扰",
                "color": (255, 165, 0),    # 橙色
                "description": "您正在经历中度的心理困扰，这可能影响您的日常生活。",
                "advice": "建议寻求专业心理健康服务。心理咨询或治疗可以帮助您更好地应对当前的困扰。"
            },
            {
                "min": 61, "max": 126,
                "level": "重度困扰",
                "color": (220, 100, 100),  # 红色
                "description": "您正在经历严重的心理困扰，这严重影响了您的日常功能。",
                "advice": "请尽快寻求专业医疗帮助。专业的心理治疗和必要时的药物治疗可以显著改善您的状况。"
            }
        ]
        
        super().__init__(name, description, questions, options, scoring_ranges)
        
        # DASS-21的维度分组
        self.dimensions = {
            "depression": [2, 4, 9, 12, 15, 16, 20],  # 抑郁维度题目索引（从0开始）
            "anxiety": [1, 3, 6, 8, 14, 18, 19],      # 焦虑维度题目索引
            "stress": [0, 5, 7, 10, 11, 13, 17]       # 压力维度题目索引
        }
    
    def calculate_dimension_scores(self, answers):
        """计算各维度分数"""
        scores = {}
        for dimension, indices in self.dimensions.items():
            dimension_score = sum(answers[i] for i in indices if i < len(answers)) * 2  # 乘以2对应DASS-42标准
            scores[dimension] = dimension_score
        return scores
    
    def interpret_dimension_score(self, dimension, score):
        """解释各维度分数"""
        if dimension == "depression":
            if score <= 9: return {"level": "正常", "color": (100, 200, 100)}
            elif score <= 13: return {"level": "轻度", "color": (250, 200, 100)}
            elif score <= 20: return {"level": "中度", "color": (255, 165, 0)}
            elif score <= 27: return {"level": "重度", "color": (255, 100, 100)}
            else: return {"level": "极重度", "color": (180, 50, 50)}
        
        elif dimension == "anxiety":
            if score <= 7: return {"level": "正常", "color": (100, 200, 100)}
            elif score <= 9: return {"level": "轻度", "color": (250, 200, 100)}
            elif score <= 14: return {"level": "中度", "color": (255, 165, 0)}
            elif score <= 19: return {"level": "重度", "color": (255, 100, 100)}
            else: return {"level": "极重度", "color": (180, 50, 50)}
        
        elif dimension == "stress":
            if score <= 14: return {"level": "正常", "color": (100, 200, 100)}
            elif score <= 18: return {"level": "轻度", "color": (250, 200, 100)}
            elif score <= 25: return {"level": "中度", "color": (255, 165, 0)}
            elif score <= 33: return {"level": "重度", "color": (255, 100, 100)}
            else: return {"level": "极重度", "color": (180, 50, 50)}
    
    def get_detailed_info(self):
        """获取DASS-21的详细信息"""
        return {
            "full_name": "Depression Anxiety Stress Scales-21",
            "developer": "Lovibond & Lovibond (1995)",
            "purpose": "评估抑郁、焦虑、压力三个维度的心理状态",
            "time_frame": "过去一周内",
            "dimensions": "包含三个维度：抑郁(7题)、焦虑(7题)、压力(7题)",
            "validity": "国际广泛使用的心理健康评估工具，具有良好的信效度",
            "note": "分数需要乘以2来对应DASS-42的标准评分"
        }