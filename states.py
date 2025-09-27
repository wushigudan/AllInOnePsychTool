"""
焦虑症工具箱 - 状态管理
定义程序的各种状态和状态转换
"""

class State:
    """程序状态枚举"""
    DISCLAIMER = 0
    MAIN_MENU = 1
    TEST_SELECTION = 2
    GAD7_TEST = 3
    PHQ9_TEST = 4
    DASS21_TEST = 5
    TEST_RESULT = 6
    BREATHING_EXERCISE = 7
    COLORING_GAME = 8
    BALLOON_POP = 9

class StateManager:
    """状态管理器"""
    def __init__(self):
        self.current_state = State.DISCLAIMER
        self.previous_state = None
        
        # 测试相关状态
        self.current_test = None
        self.test_score = 0
        self.current_question = 0
        self.test_answers = []
        
    def set_state(self, new_state):
        """设置新状态"""
        self.previous_state = self.current_state
        self.current_state = new_state
        
        # 重置测试状态（当返回主菜单时）
        if new_state == State.MAIN_MENU:
            self.reset_test_state()
    
    def reset_test_state(self):
        """重置测试相关状态"""
        self.current_test = None
        self.test_score = 0
        self.current_question = 0
        self.test_answers = []
    
    def start_test(self, test_type):
        """开始特定类型的测试"""
        self.reset_test_state()
        self.current_test = test_type  # 在reset之后设置
        
        # 根据测试类型设置对应状态
        if test_type == "GAD7":
            self.set_state(State.GAD7_TEST)
        elif test_type == "PHQ9":
            self.set_state(State.PHQ9_TEST)
        elif test_type == "DASS21":
            self.set_state(State.DASS21_TEST)
    
    def navigate_question(self, direction):
        """导航测试题目"""
        if self.current_test:
            from tests import get_test_by_name
            test = get_test_by_name(self.current_test)
            
            if test:
                if direction == 1 and self.current_question < len(test.questions):
                    self.current_question += 1
                elif direction == -1 and self.current_question > 0:
                    self.current_question -= 1
    
    def handle_test_selection(self, option_index):
        """处理测试选项选择"""
        if not self.current_test:
            return
            
        from tests import get_test_by_name
        test = get_test_by_name(self.current_test)
        
        if test and self.current_question < len(test.questions):
            # 确保answers列表足够长
            while len(self.test_answers) <= self.current_question:
                self.test_answers.append(None)
            
            # 如果之前已经选择过，先减去之前的分数
            if self.test_answers[self.current_question] is not None:
                self.test_score -= self.test_answers[self.current_question]
            
            self.test_answers[self.current_question] = option_index
            self.test_score += option_index
            
            # 自动进入下一题或完成测试
            if self.current_question < len(test.questions) - 1:
                self.current_question += 1
            else:
                self.set_state(State.TEST_RESULT)