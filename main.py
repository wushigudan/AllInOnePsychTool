"""
焦虑症患者工具箱 - 主程序
模块化版本，包含GAD-7、PHQ-9、DASS-21标准心理测试和放松游戏
"""

import pygame
import sys
from config import *
from states import State, StateManager
from ui import Button, ButtonGroup, ScreenRenderer
from tests import get_test_by_name, get_all_tests
from games import BreathingExercise, ColoringGame, BalloonGame

class AnxietyToolbox:
    """焦虑症工具箱主类"""
    
    def __init__(self):
        # 初始化pygame
        pygame.init()
        pygame.font.init()
        pygame.mixer.init()
        
        # 创建屏幕
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("焦虑症患者工具箱 - 专业版")
        
        # 初始化字体
        self.fonts = init_fonts()
        
        # 创建状态管理器
        self.state_manager = StateManager()
        
        # 创建屏幕渲染器
        self.renderer = ScreenRenderer(self.screen, self.fonts)
        
        # 创建按钮组
        self.button_group = ButtonGroup()
        
        # 创建游戏实例
        self.breathing_exercise = BreathingExercise()
        self.coloring_game = ColoringGame()
        self.balloon_game = BalloonGame()
        
        # 初始化按钮
        self.setup_buttons()
        
        # 游戏循环控制
        self.clock = pygame.time.Clock()
        self.running = True
    
    def setup_buttons(self):
        """设置所有按钮"""
        # 免责声明按钮
        self.disclaimer_button = Button(
            SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT - 100, 200, 50,
            "同意并继续", lambda: self.state_manager.set_state(State.MAIN_MENU)
        )
        
        # 主菜单按钮
        self.main_menu_buttons = [
            Button(SCREEN_WIDTH//2 - 150, 200, 300, 60, "心理健康测试", 
                   lambda: self.state_manager.set_state(State.TEST_SELECTION)),
            Button(SCREEN_WIDTH//2 - 150, 280, 300, 60, "呼吸练习", 
                   lambda: self.start_game(State.BREATHING_EXERCISE)),
            Button(SCREEN_WIDTH//2 - 150, 360, 300, 60, "填色游戏", 
                   lambda: self.start_game(State.COLORING_GAME)),
            Button(SCREEN_WIDTH//2 - 150, 440, 300, 60, "气球游戏", 
                   lambda: self.start_game(State.BALLOON_POP))
        ]
        
        # 测试选择按钮
        self.test_selection_buttons = [
            Button(SCREEN_WIDTH//2 - 150, 250, 300, 60, "GAD-7 焦虑量表", 
                   lambda: self.state_manager.start_test("GAD7")),
            Button(SCREEN_WIDTH//2 - 150, 330, 300, 60, "PHQ-9 抑郁量表", 
                   lambda: self.state_manager.start_test("PHQ9")),
            Button(SCREEN_WIDTH//2 - 150, 410, 300, 60, "DASS-21 综合量表", 
                   lambda: self.state_manager.start_test("DASS21"))
        ]
        
        # 通用按钮
        self.back_button = Button(50, 30, 120, 40, "返回", 
                                 lambda: self.state_manager.set_state(State.MAIN_MENU))
        
        self.back_to_test_button = Button(50, 30, 120, 40, "返回", 
                                         lambda: self.state_manager.set_state(State.TEST_SELECTION))
        
        self.result_button = Button(SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT - 80, 200, 50, 
                                   "返回测试选择", lambda: self.state_manager.set_state(State.TEST_SELECTION))
        
        # 测试导航按钮
        self.prev_question_button = Button(SCREEN_WIDTH//2 - 300, SCREEN_HEIGHT - 80, 150, 40, 
                                          "上一题", lambda: self.state_manager.navigate_question(-1))
        
        self.next_question_button = Button(SCREEN_WIDTH//2 + 150, SCREEN_HEIGHT - 80, 150, 40, 
                                          "下一题", lambda: self.state_manager.navigate_question(1))
        
        # 游戏重置按钮
        self.reset_game_button = Button(SCREEN_WIDTH - 150, 30, 100, 40, "重新开始", self.reset_current_game)
    
    def start_game(self, game_state):
        """开始游戏"""
        self.state_manager.set_state(game_state)
        if game_state == State.BREATHING_EXERCISE:
            self.breathing_exercise.reset()
        elif game_state == State.COLORING_GAME:
            self.coloring_game.reset()
        elif game_state == State.BALLOON_POP:
            self.balloon_game.reset()
    
    def reset_current_game(self):
        """重置当前游戏"""
        if self.state_manager.current_state == State.BREATHING_EXERCISE:
            self.breathing_exercise.reset()
        elif self.state_manager.current_state == State.COLORING_GAME:
            self.coloring_game.reset()
        elif self.state_manager.current_state == State.BALLOON_POP:
            self.balloon_game.reset()
    
    def update_button_group(self):
        """根据当前状态更新按钮组"""
        self.button_group.clear()
        
        if self.state_manager.current_state == State.DISCLAIMER:
            self.button_group.add_button(self.disclaimer_button)
            
        elif self.state_manager.current_state == State.MAIN_MENU:
            self.button_group.add_buttons(self.main_menu_buttons)
            
        elif self.state_manager.current_state == State.TEST_SELECTION:
            self.button_group.add_button(self.back_button)
            self.button_group.add_buttons(self.test_selection_buttons)
            
        elif self.state_manager.current_state in [State.GAD7_TEST, State.PHQ9_TEST, State.DASS21_TEST]:
            self.button_group.add_button(self.back_to_test_button)
            if self.state_manager.current_question > 0:
                self.button_group.add_button(self.prev_question_button)
            
            test = get_test_by_name(self.state_manager.current_test)
            if test and self.state_manager.current_question < len(test.questions):
                self.button_group.add_button(self.next_question_button)
                
        elif self.state_manager.current_state == State.TEST_RESULT:
            self.button_group.add_button(self.result_button)
            
        elif self.state_manager.current_state in [State.BREATHING_EXERCISE, State.COLORING_GAME, State.BALLOON_POP]:
            self.button_group.add_button(self.back_button)
            self.button_group.add_button(self.reset_game_button)
    
    def handle_events(self):
        """处理事件"""
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            
            # 更新按钮悬停状态
            self.button_group.check_hover(mouse_pos)
            
            # 处理按钮点击
            if self.button_group.handle_event(event):
                continue
            
            # 处理测试选项点击
            if (self.state_manager.current_state in [State.GAD7_TEST, State.PHQ9_TEST, State.DASS21_TEST] and
                event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
                
                # 检查返回按钮点击
                back_rect = pygame.Rect(20, 20, 80, 30)
                if back_rect.collidepoint(mouse_pos):
                    self.state_manager.set_state(State.TEST_SELECTION)
                else:
                    # 检查选项点击
                    test = get_test_by_name(self.state_manager.current_test)
                    if test and self.state_manager.current_question < len(test.questions):
                        option_start_y = 350  # 更新后的位置
                        for i in range(len(test.options)):
                            option_rect = pygame.Rect(SCREEN_WIDTH//2 - 250, option_start_y + i*65, 500, 50)
                            if option_rect.collidepoint(mouse_pos):
                                self.state_manager.handle_test_selection(i)
                                break
            
            # 处理游戏特定事件
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.state_manager.current_state == State.COLORING_GAME:
                    self.coloring_game.handle_click(mouse_pos)
                elif self.state_manager.current_state == State.BALLOON_POP:
                    self.balloon_game.handle_click(mouse_pos)
    
    def update(self):
        """更新游戏状态"""
        # 更新按钮组
        self.update_button_group()
        
        # 更新游戏状态
        if self.state_manager.current_state == State.BREATHING_EXERCISE:
            self.breathing_exercise.update()
        elif self.state_manager.current_state == State.BALLOON_POP:
            self.balloon_game.update()
    
    def render(self):
        """渲染屏幕"""
        if self.state_manager.current_state == State.DISCLAIMER:
            self.renderer.draw_disclaimer(self.button_group)
            
        elif self.state_manager.current_state == State.MAIN_MENU:
            self.renderer.draw_main_menu(self.button_group)
            
        elif self.state_manager.current_state == State.TEST_SELECTION:
            self.renderer.draw_test_selection(self.button_group)
            
        elif self.state_manager.current_state in [State.GAD7_TEST, State.PHQ9_TEST, State.DASS21_TEST]:
            test = get_test_by_name(self.state_manager.current_test)
            if test:
                self.renderer.draw_test_screen(self.state_manager, test, self.button_group)
            else:
                # 如果测试对象为空，返回测试选择页面
                self.state_manager.set_state(State.TEST_SELECTION)
            
        elif self.state_manager.current_state == State.TEST_RESULT:
            test = get_test_by_name(self.state_manager.current_test)
            if test:
                self.renderer.draw_test_result(self.state_manager, test, self.button_group)
            else:
                # 如果测试对象为空，返回测试选择页面
                self.state_manager.set_state(State.TEST_SELECTION)
            
        elif self.state_manager.current_state == State.BREATHING_EXERCISE:
            self.breathing_exercise.draw(self.screen, self.fonts, self.button_group)
            
        elif self.state_manager.current_state == State.COLORING_GAME:
            self.coloring_game.draw(self.screen, self.fonts, self.button_group)
            
        elif self.state_manager.current_state == State.BALLOON_POP:
            self.balloon_game.draw(self.screen, self.fonts, self.button_group)
    
    def run(self):
        """主游戏循环"""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

def main():
    """主函数"""
    try:
        app = AnxietyToolbox()
        app.run()
    except Exception as e:
        print(f"程序运行出错: {e}")
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    main()