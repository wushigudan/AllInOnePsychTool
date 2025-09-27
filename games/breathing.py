"""
呼吸练习游戏
4-4-6呼吸法：吸气4秒，屏息4秒，呼气6秒
"""

import pygame
import time
import math
from pygame import gfxdraw
from config import *

class BreathingExercise:
    """呼吸练习类"""
    
    def __init__(self):
        self.breath_progress = 0
        self.breath_phase = 0  # 0: inhale, 1: hold, 2: exhale
        self.breath_colors = [(100, 180, 255), (150, 220, 150), (255, 200, 100)]
        self.breath_times = [4, 4, 6]  # 吸气、屏息、呼气时间（秒）
        self.breath_start_time = 0
        self.session_start_time = time.time()
        self.total_cycles = 0
        
    def update(self):
        """更新呼吸状态"""
        current_time = time.time()
        if self.breath_start_time == 0:
            self.breath_start_time = current_time
        
        phase_duration = self.breath_times[self.breath_phase]
        elapsed = current_time - self.breath_start_time
        
        if elapsed > phase_duration:
            self.breath_start_time = current_time
            self.breath_phase = (self.breath_phase + 1) % 3
            elapsed = 0
            
            # 如果完成一个完整循环（回到吸气阶段）
            if self.breath_phase == 0:
                self.total_cycles += 1
        
        self.breath_progress = elapsed / phase_duration
    
    def draw(self, screen, fonts, button_group):
        """绘制呼吸练习界面"""
        screen.fill(BACKGROUND)
        
        title = fonts['heading'].render("呼吸练习", True, ACCENT)
        screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 30))
        
        # 绘制说明
        instructions = [
            "4-4-6 呼吸法：吸气4秒 → 屏息4秒 → 呼气6秒",
            "跟随圆圈的节奏进行深呼吸",
            "深呼吸有助于激活副交感神经系统，降低焦虑和压力"
        ]
        
        for i, instruction in enumerate(instructions):
            text = fonts['normal'].render(instruction, True, TEXT_COLOR)
            screen.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, 80 + i*30))
        
        # 绘制呼吸动画
        center_x, center_y = SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20
        max_radius = 120
        
        # 根据呼吸阶段计算圆圈大小
        if self.breath_phase == 0:  # 吸气
            radius = int(max_radius * (0.3 + 0.7 * self.breath_progress))
        elif self.breath_phase == 1:  # 屏息
            radius = max_radius
        else:  # 呼气
            radius = int(max_radius * (1 - 0.7 * self.breath_progress))
        
        color = self.breath_colors[self.breath_phase]
        
        # 绘制多层同心圆创造呼吸效果
        for i in range(6, 0, -1):
            alpha = max(50, 200 - i * 25)
            circle_radius = radius + i * 8
            
            # 创建带透明度的表面
            circle_surface = pygame.Surface((circle_radius * 2, circle_radius * 2), pygame.SRCALPHA)
            circle_color = (*color, alpha)
            pygame.draw.circle(circle_surface, circle_color, (circle_radius, circle_radius), circle_radius)
            
            screen.blit(circle_surface, (center_x - circle_radius, center_y - circle_radius))
        
        # 绘制主圆圈
        pygame.draw.circle(screen, color, (center_x, center_y), radius)
        pygame.draw.circle(screen, ACCENT, (center_x, center_y), radius, 4)
        
        # 绘制呼吸阶段文本
        phase_texts = ["深吸气...", "屏住呼吸...", "慢慢呼气..."]
        phase_text = fonts['heading'].render(phase_texts[self.breath_phase], True, color)
        screen.blit(phase_text, (SCREEN_WIDTH//2 - phase_text.get_width()//2, center_y + max_radius + 40))
        
        # 绘制当前阶段计时
        remaining_time = self.breath_times[self.breath_phase] - (self.breath_progress * self.breath_times[self.breath_phase])
        timer_text = fonts['normal'].render(f"{int(remaining_time) + 1}秒", True, TEXT_COLOR)
        screen.blit(timer_text, (SCREEN_WIDTH//2 - timer_text.get_width()//2, center_y + max_radius + 80))
        
        # 绘制统计信息
        session_time = int(time.time() - self.session_start_time)
        stats_y = SCREEN_HEIGHT - 120
        
        cycle_text = fonts['small'].render(f"完成循环: {self.total_cycles}", True, TEXT_COLOR)
        screen.blit(cycle_text, (50, stats_y))
        
        time_text = fonts['small'].render(f"练习时间: {session_time//60}分{session_time%60}秒", True, TEXT_COLOR)
        screen.blit(time_text, (50, stats_y + 25))
        
        # 绘制呼吸益处提示
        if self.total_cycles > 0 and self.total_cycles % 5 == 0 and self.breath_phase == 0:
            benefits = [
                "很好！继续保持深呼吸",
                "您正在激活副交感神经系统",
                "深呼吸有助于降低心率和血压",
                "持续练习可以减少焦虑和压力"
            ]
            benefit_text = benefits[(self.total_cycles // 5 - 1) % len(benefits)]
            
            benefit_surface = fonts['small'].render(benefit_text, True, GREEN)
            benefit_rect = pygame.Rect(SCREEN_WIDTH//2 - 200, stats_y, 400, 50)
            pygame.draw.rect(screen, LIGHT_GREEN, benefit_rect, border_radius=10)
            screen.blit(benefit_surface, (SCREEN_WIDTH//2 - benefit_surface.get_width()//2, stats_y + 15))
        
        button_group.draw_all(screen, fonts['normal'])
    
    def reset(self):
        """重置呼吸练习"""
        self.breath_progress = 0
        self.breath_phase = 0
        self.breath_start_time = 0
        self.session_start_time = time.time()
        self.total_cycles = 0