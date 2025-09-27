"""
PHQ-9 患者健康问卷-9
这是抑郁症筛查的金标准工具
"""

from tests import BaseTest

class PHQ9Test(BaseTest):
    """PHQ-9 患者健康问卷-9"""
    
    def __init__(self):
        name = "PHQ-9"
        description = "患者健康问卷-9 - 评估抑郁症状严重程度"
        
        questions = [
            "1. 做事时提不起劲或没有兴趣",
            "2. 感到心情低落、沮丧或绝望",
            "3. 入睡困难、睡不安稳或睡眠过多",
            "4. 感觉疲倦或没有活力",
            "5. 食欲不振或吃太多",
            "6. 觉得自己很糟糕，或觉得自己很失败，或让自己或家人失望",
            "7. 对事物专注有困难，例如阅读报纸或看电视时",
            "8. 动作或说话速度缓慢到别人已经察觉，或正好相反——烦躁或坐立不安、动来动去的情况超过平常",
            "9. 有不如死掉或用某种方式伤害自己的念头"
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
                "level": "无抑郁症状",
                "color": (100, 200, 100),  # 绿色
                "description": "您目前没有明显的抑郁症状。",
                "advice": "继续保持积极的生活态度，保持健康的生活方式。定期运动、充足睡眠和良好的社交关系有助于维持心理健康。"
            },
            {
                "min": 5, "max": 9,
                "level": "轻度抑郁",
                "color": (250, 200, 100),  # 黄色
                "description": "您可能正在经历轻度的抑郁症状。",
                "advice": "建议增加社交活动，保持规律作息，尝试放松技巧。如果症状持续超过两周，建议咨询心理健康专业人士。"
            },
            {
                "min": 10, "max": 14,
                "level": "中度抑郁",
                "color": (255, 165, 0),    # 橙色
                "description": "您正在经历中度的抑郁症状，这可能影响您的日常生活和工作。",
                "advice": "强烈建议寻求专业心理健康服务。心理治疗（如认知行为疗法）对中度抑郁非常有效。同时保持规律运动和健康饮食。"
            },
            {
                "min": 15, "max": 19,
                "level": "中重度抑郁",
                "color": (255, 100, 100),  # 红色
                "description": "您正在经历中重度的抑郁症状，这严重影响了您的日常功能。",
                "advice": "请尽快寻求专业医疗帮助。可能需要心理治疗和药物治疗的结合。请不要独自承受，寻求家人朋友的支持。"
            },
            {
                "min": 20, "max": 27,
                "level": "重度抑郁",
                "color": (180, 50, 50),    # 深红色
                "description": "您正在经历严重的抑郁症状，这严重影响了您的生活质量。",
                "advice": "请立即寻求专业医疗帮助。如果您有自伤或自杀的想法，请立即联系心理危机干预热线或前往医院急诊科。"
            }
        ]
        
        super().__init__(name, description, questions, options, scoring_ranges)
    
    def interpret_score(self, score):
        """特殊的分数解释，考虑第9题的特殊性"""
        interpretation = super().interpret_score(score)
        
        # 如果第9题（自伤想法）得分大于0，需要特别关注
        # 这需要在调用时传入具体的答案数组
        return interpretation
    
    def check_suicide_risk(self, answers):
        """检查自杀风险（第9题）"""
        if len(answers) >= 9 and answers[8] > 0:
            return {
                "has_risk": True,
                "level": answers[8],
                "message": "您在第9题中表示有自伤或自杀的想法。这是一个严重的警告信号，请立即寻求专业帮助。"
            }
        return {"has_risk": False}
    
    def get_detailed_info(self):
        """获取PHQ-9的详细信息"""
        return {
            "full_name": "Patient Health Questionnaire-9",
            "developer": "Kroenke, Spitzer, & Williams (2001)",
            "purpose": "筛查抑郁症，评估抑郁症状的严重程度",
            "time_frame": "过去两周内",
            "validity": "抑郁症筛查的金标准，被全球医疗机构广泛使用",
            "special_note": "第9题涉及自伤想法，任何非零分都需要立即关注",
            "crisis_hotline": "如有自杀想法，请拨打心理危机干预热线：400-161-9995"
        }