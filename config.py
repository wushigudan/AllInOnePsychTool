"""
焦虑症工具箱 - 配置文件
包含颜色、字体、屏幕尺寸等配置
"""
import pygame

# 屏幕尺寸
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700

# 颜色定义
BACKGROUND = (240, 245, 255)
ACCENT = (70, 130, 180)
LIGHT_ACCENT = (100, 160, 210)
BUTTON_COLOR = (70, 130, 180)
BUTTON_HOVER = (90, 150, 200)
TEXT_COLOR = (50, 70, 100)
LIGHT_TEXT = (240, 245, 255)
WHITE = (255, 255, 255)
GREEN = (100, 200, 100)
RED = (220, 100, 100)
YELLOW = (250, 200, 100)
PURPLE = (180, 120, 200)
LIGHT_GREEN = (200, 240, 200)
LIGHT_RED = (240, 200, 200)
LIGHT_YELLOW = (255, 240, 200)

# 字体初始化函数
def init_fonts():
    """初始化字体"""
    pygame.font.init()
    return {
        'title': pygame.font.SysFont("simhei", 48),
        'heading': pygame.font.SysFont("simhei", 36),
        'normal': pygame.font.SysFont("simhei", 24),
        'small': pygame.font.SysFont("simhei", 20)
    }

# 测试量表来源信息
TEST_SOURCES = {
    "GAD-7": {
        "full_name": "广泛性焦虑障碍量表-7",
        "source": "由Spitzer等人于2006年开发",
        "authority": "世界卫生组织(WHO)推荐使用",
        "reference": "Spitzer, R. L., et al. (2006). A brief measure for assessing generalized anxiety disorder. Archives of Internal Medicine, 166(10), 1092-1097.",
        "description": "国际标准焦虑症筛查工具，广泛应用于临床和研究领域"
    },
    "PHQ-9": {
        "full_name": "患者健康问卷-9",
        "source": "由Kroenke等人于2001年开发",
        "authority": "美国精神病学会认可",
        "reference": "Kroenke, K., et al. (2001). The PHQ-9: validity of a brief depression severity measure. Journal of General Internal Medicine, 16(9), 606-613.",
        "description": "抑郁症筛查的金标准工具，包含自杀风险评估"
    },
    "DASS-21": {
        "full_name": "抑郁焦虑压力量表-21",
        "source": "由Lovibond等人于1995年开发",
        "authority": "国际心理学会认可",
        "reference": "Lovibond, S. H., & Lovibond, P. F. (1995). Manual for the Depression Anxiety Stress Scales. Psychology Foundation of Australia.",
        "description": "评估抑郁、焦虑、压力三个维度的综合心理健康评估工具"
    }
}

# 免责声明
DISCLAIMER_TEXT = [
    "免责声明：",
    "1. 本工具箱提供的所有内容，包括心理测试工具和解压游戏，仅供娱乐和参考用途，",
    "   不能替代专业医疗诊断、治疗或建议。",
    "2. 如果您正在经历严重的焦虑或抑郁症状，请务必咨询专业的医疗人员、",
    "   心理医生或其他合格的健康服务提供者。",
    "3. 本程序的开发者和分发者不对因使用本程序而导致的任何直接或间接损失承担责任，",
    "   包括但不限于因依赖程序内容而导致的任何健康问题。",
    "4. 测试结果仅供参考，不能作为任何临床诊断的依据。",
    "5. 解压游戏的效果因人而异，不能保证对每个人都有效。",
    "6. 继续使用本程序即表示您理解并同意上述免责条款。",
    "",
    "测试量表来源：",
    "• GAD-7: 世界卫生组织推荐的国际标准焦虑症筛查工具 (Spitzer等, 2006)",
    "• PHQ-9: 美国精神病学会认可的抑郁症筛查金标准 (Kroenke等, 2001)",
    "• DASS-21: 国际心理学会认可的综合心理健康评估工具 (Lovibond等, 1995)",
    "",
    "点击任意位置继续..."
]