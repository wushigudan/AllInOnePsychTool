"""
屏幕渲染器
负责绘制各个屏幕界面
"""

import pygame
import random
import math
import time
from config import *
from states import State

class ScreenRenderer:
    """屏幕渲染器"""
    
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts
        
    def draw_disclaimer(self, button_group):
        """绘制免责声明屏幕"""
        self.screen.fill(BACKGROUND)
        
        title = self.fonts['title'].render("焦虑症患者工具箱", True, ACCENT)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 30))
        
        # 绘制免责声明框
        disclaimer_rect = pygame.Rect(50, 80, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 200)
        pygame.draw.rect(self.screen, LIGHT_GREEN, disclaimer_rect, border_radius=10)
        pygame.draw.rect(self.screen, ACCENT, disclaimer_rect, width=2, border_radius=10)
        
        for i, line in enumerate(DISCLAIMER_TEXT):
            text = self.fonts['small'].render(line, True, TEXT_COLOR)
            self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 100 + i*30))
        
        button_group.draw_all(self.screen, self.fonts['normal'])
    
    def draw_main_menu(self, button_group):
        """绘制主菜单"""
        self.screen.fill(BACKGROUND)
        
        # 绘制背景装饰
        for i in range(20):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            size = random.randint(2, 8)
            color = (200, 220, 240)
            pygame.draw.circle(self.screen, color, (x, y), size)
        
        title = self.fonts['title'].render("焦虑症患者工具箱", True, ACCENT)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 80))
        
        subtitle = self.fonts['normal'].render("请选择一个功能", True, TEXT_COLOR)
        self.screen.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, 150))
        
        button_group.draw_all(self.screen, self.fonts['normal'])
    
    def draw_test_selection(self, button_group):
        """绘制测试选择屏幕"""
        self.screen.fill(BACKGROUND)
        
        title = self.fonts['heading'].render("心理健康测试", True, ACCENT)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 30))
        
        subtitle = self.fonts['normal'].render("请选择一个标准化心理测试量表（基于国际权威量表）", True, TEXT_COLOR)
        self.screen.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, 80))
        
        # 绘制测试说明（包含来源信息）
        descriptions = [
            "GAD-7: 评估焦虑症状严重程度 (7题，约2分钟) - WHO推荐",
            "PHQ-9: 评估抑郁症状严重程度 (9题，约3分钟) - 美国精神病学会认可", 
            "DASS-21: 综合评估抑郁、焦虑、压力 (21题，约5分钟) - 国际心理学会认可"
        ]
        
        for i, desc in enumerate(descriptions):
            text = self.fonts['small'].render(desc, True, TEXT_COLOR)
            self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 120 + i*22))
        
        # 添加来源说明
        source_note = self.fonts['small'].render("所有量表均基于国际标准化心理测试工具", True, LIGHT_ACCENT)
        self.screen.blit(source_note, (SCREEN_WIDTH//2 - source_note.get_width()//2, 190))
        
        button_group.draw_all(self.screen, self.fonts['normal'])
    
    def draw_test_screen(self, state_manager, test, button_group):
        """绘制测试屏幕"""
        if test is None:
            return
            
        self.screen.fill(BACKGROUND)
        
        # 绘制返回按钮（放在左上角，避免与标题重叠）
        back_text = self.fonts['small'].render("← 返回", True, ACCENT)
        back_rect = pygame.Rect(20, 20, back_text.get_width() + 20, 30)
        pygame.draw.rect(self.screen, WHITE, back_rect, border_radius=5)
        pygame.draw.rect(self.screen, ACCENT, back_rect, 2, border_radius=5)
        self.screen.blit(back_text, (30, 25))
        
        # 绘制标题（向下移动，避免与返回按钮重叠）
        title = self.fonts['heading'].render(f"{test.name} - {test.description}", True, ACCENT)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 70))
        
        # 绘制进度
        progress_text = self.fonts['normal'].render(
            f"进度: {state_manager.current_question+1}/{len(test.questions)}", 
            True, TEXT_COLOR
        )
        self.screen.blit(progress_text, (SCREEN_WIDTH - progress_text.get_width() - 50, 115))
        
        # 绘制进度条
        progress_width = SCREEN_WIDTH - 100
        pygame.draw.rect(self.screen, LIGHT_ACCENT, (50, 150, progress_width, 20), border_radius=10)
        current_progress = progress_width * (state_manager.current_question+1) / len(test.questions)
        pygame.draw.rect(self.screen, ACCENT, (50, 150, current_progress, 20), border_radius=10)
        
        if state_manager.current_question < len(test.questions):
            # 绘制当前问题
            question_text = test.questions[state_manager.current_question]
            
            # 处理长文本换行
            words = question_text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + " " + word if current_line else word
                if self.fonts['heading'].size(test_line)[0] < SCREEN_WIDTH - 100:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            if current_line:
                lines.append(current_line)
            
            # 绘制问题文本（向下移动，给进度条留出空间）
            start_y = 190
            for i, line in enumerate(lines):
                question = self.fonts['heading'].render(line, True, TEXT_COLOR)
                self.screen.blit(question, (SCREEN_WIDTH//2 - question.get_width()//2, start_y + i*40))
            
            # 绘制选项（向下移动，避免与问题重叠）
            option_start_y = 350  # 进一步增加间距
            for i, option in enumerate(test.options):
                y_pos = option_start_y + i*65  # 增加选项间距
                option_rect = pygame.Rect(SCREEN_WIDTH//2 - 250, y_pos, 500, 50)  # 增加选项宽度
                hovered = option_rect.collidepoint(pygame.mouse.get_pos())
                
                # 检查是否已选择该选项
                selected = (len(state_manager.test_answers) > state_manager.current_question and 
                           state_manager.test_answers[state_manager.current_question] == i)
                
                color = LIGHT_ACCENT if hovered or selected else ACCENT
                pygame.draw.rect(self.screen, color, option_rect, border_radius=8)
                
                option_text = self.fonts['normal'].render(option, True, LIGHT_TEXT)
                self.screen.blit(option_text, (option_rect.centerx - option_text.get_width()//2, 
                                             option_rect.centery - option_text.get_height()//2))
        
        # 不再绘制button_group，因为我们已经手动绘制了返回按钮
    
    def draw_test_result(self, state_manager, test, button_group):
        """绘制测试结果屏幕"""
        if test is None:
            return
            
        self.screen.fill(BACKGROUND)
        
        title = self.fonts['heading'].render(f"{test.name} 测试结果", True, ACCENT)
        self.screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 30))
        
        # 计算并显示总分
        total_score = state_manager.test_score
        max_score = len(test.questions) * (len(test.options) - 1)
        
        score_text = self.fonts['heading'].render(f"您的得分: {total_score}/{max_score}", True, TEXT_COLOR)
        self.screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, 80))
        
        # 获取解释
        interpretation = test.interpret_score(total_score)
        
        # 显示等级
        level_text = self.fonts['heading'].render(interpretation["level"], True, interpretation["color"])
        self.screen.blit(level_text, (SCREEN_WIDTH//2 - level_text.get_width()//2, 130))
        
        # 绘制结果框
        result_rect = pygame.Rect(50, 180, SCREEN_WIDTH - 100, 300)
        result_color = tuple(min(255, c + 50) for c in interpretation["color"])
        pygame.draw.rect(self.screen, result_color, result_rect, border_radius=10)
        pygame.draw.rect(self.screen, interpretation["color"], result_rect, width=3, border_radius=10)
        
        # 显示描述和建议
        y_offset = 200
        
        # 描述
        desc_lines = self._wrap_text(interpretation["description"], SCREEN_WIDTH - 120)
        for line in desc_lines:
            text = self.fonts['normal'].render(line, True, TEXT_COLOR)
            self.screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, y_offset))
            y_offset += 30
        
        y_offset += 20
        
        # 建议
        advice_title = self.fonts['normal'].render("建议：", True, TEXT_COLOR)
        self.screen.blit(advice_title, (70, y_offset))
        y_offset += 35
        
        advice_lines = self._wrap_text(interpretation["advice"], SCREEN_WIDTH - 140)
        for line in advice_lines:
            text = self.fonts['small'].render(line, True, TEXT_COLOR)
            self.screen.blit(text, (90, y_offset))
            y_offset += 25
        
        # 特殊处理：如果是PHQ-9，检查自杀风险
        if test.name == "PHQ-9":
            suicide_risk = test.check_suicide_risk(state_manager.test_answers)
            if suicide_risk["has_risk"]:
                warning_rect = pygame.Rect(50, y_offset + 20, SCREEN_WIDTH - 100, 80)
                pygame.draw.rect(self.screen, (255, 200, 200), warning_rect, border_radius=10)
                pygame.draw.rect(self.screen, (200, 0, 0), warning_rect, width=3, border_radius=10)
                
                warning_text = self.fonts['small'].render("⚠️ " + suicide_risk["message"], True, (150, 0, 0))
                self.screen.blit(warning_text, (70, y_offset + 30))
                
                hotline_text = self.fonts['small'].render("心理危机干预热线：400-161-9995", True, (150, 0, 0))
                self.screen.blit(hotline_text, (70, y_offset + 55))
        
        # 如果是DASS-21，显示各维度分数
        if test.name == "DASS-21":
            self._draw_dass21_dimensions(test, state_manager.test_answers, y_offset + 30)
        
        button_group.draw_all(self.screen, self.fonts['normal'])
    
    def _draw_dass21_dimensions(self, test, answers, start_y):
        """绘制DASS-21的维度分析"""
        dimension_scores = test.calculate_dimension_scores(answers)
        dimension_names = {"depression": "抑郁", "anxiety": "焦虑", "stress": "压力"}
        
        title = self.fonts['normal'].render("各维度分析：", True, TEXT_COLOR)
        self.screen.blit(title, (70, start_y))
        
        y_pos = start_y + 35
        for dimension, score in dimension_scores.items():
            interpretation = test.interpret_dimension_score(dimension, score)
            
            dim_text = f"{dimension_names[dimension]}: {score}分 - {interpretation['level']}"
            text = self.fonts['small'].render(dim_text, True, interpretation['color'])
            self.screen.blit(text, (90, y_pos))
            y_pos += 25
    
    def _wrap_text(self, text, max_width):
        """文本换行处理"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if self.fonts['small'].size(test_line)[0] < max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        
        return lines