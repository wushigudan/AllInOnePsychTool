"""
气球游戏
点击上升的气球来放松和专注
"""

import pygame
import random
import math
import time
from config import *

class BalloonGame:
    """气球游戏类"""
    
    def __init__(self):
        self.balloons = []
        self.popped_count = 0
        self.missed_count = 0
        self.game_start_time = time.time()
        self.spawn_timer = 0
        self.spawn_interval = 2.0  # 每2秒生成一个气球
        self.generate_initial_balloons()
        
    def generate_initial_balloons(self):
        """生成初始气球"""
        self.balloons = []
        for i in range(15):
            self.spawn_balloon()
    
    def spawn_balloon(self):
        """生成新气球"""
        balloon = {
            "x": random.randint(60, SCREEN_WIDTH - 60),
            "y": SCREEN_HEIGHT + random.randint(0, 100),
            "speed": random.uniform(0.8, 2.5),
            "color": (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255)),
            "size": random.randint(25, 50),
            "popped": False,
            "pop_time": 0,
            "sway": random.uniform(-0.5, 0.5),  # 左右摆动
            "sway_offset": random.uniform(0, math.pi * 2)
        }
        self.balloons.append(balloon)
    
    def update(self):
        """更新游戏状态"""
        current_time = time.time()
        
        # 定期生成新气球
        if current_time - self.spawn_timer > self.spawn_interval:
            self.spawn_balloon()
            self.spawn_timer = current_time
            # 随着时间推移，生成速度稍微加快
            self.spawn_interval = max(1.0, 2.0 - (current_time - self.game_start_time) * 0.01)
        
        # 更新气球位置
        for balloon in self.balloons[:]:  # 使用切片复制列表以安全删除
            if balloon["popped"]:
                # 处理爆炸效果
                if current_time - balloon["pop_time"] > 1.5:
                    self.balloons.remove(balloon)
            else:
                # 更新位置
                balloon["y"] -= balloon["speed"]
                # 添加左右摆动效果
                balloon["x"] += balloon["sway"] * math.sin(current_time * 2 + balloon["sway_offset"])
                
                # 如果气球飞出屏幕顶部，移除并计为错过
                if balloon["y"] < -balloon["size"]:
                    self.balloons.remove(balloon)
                    self.missed_count += 1
    
    def handle_click(self, pos):
        """处理点击事件"""
        for balloon in self.balloons:
            if not balloon["popped"]:
                distance = math.sqrt((pos[0] - balloon["x"])**2 + (pos[1] - balloon["y"])**2)
                if distance <= balloon["size"]:
                    balloon["popped"] = True
                    balloon["pop_time"] = time.time()
                    self.popped_count += 1
                    return True
        return False
    
    def draw(self, screen, fonts, button_group):
        """绘制气球游戏界面"""
        screen.fill(BACKGROUND)
        
        title = fonts['heading'].render("气球游戏", True, ACCENT)
        screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 20))
        
        instruction = fonts['normal'].render("点击上升的气球 - 专注于目标有助于分散焦虑", True, TEXT_COLOR)
        screen.blit(instruction, (SCREEN_WIDTH//2 - instruction.get_width()//2, 60))
        
        # 绘制气球
        current_time = time.time()
        for balloon in self.balloons:
            if balloon["popped"]:
                # 绘制爆炸效果
                explosion_progress = current_time - balloon["pop_time"]
                if explosion_progress < 1.5:
                    self.draw_explosion(screen, balloon, explosion_progress)
            else:
                self.draw_balloon(screen, balloon)
        
        # 绘制统计信息
        stats_y = SCREEN_HEIGHT - 80
        
        popped_text = fonts['normal'].render(f"已击中: {self.popped_count}", True, GREEN)
        screen.blit(popped_text, (50, stats_y))
        
        missed_text = fonts['normal'].render(f"错过: {self.missed_count}", True, RED)
        screen.blit(missed_text, (200, stats_y))
        
        # 计算准确率
        total_attempts = self.popped_count + self.missed_count
        if total_attempts > 0:
            accuracy = (self.popped_count / total_attempts) * 100
            accuracy_text = fonts['normal'].render(f"准确率: {accuracy:.1f}%", True, TEXT_COLOR)
            screen.blit(accuracy_text, (350, stats_y))
        
        # 游戏时间
        game_time = int(current_time - self.game_start_time)
        time_text = fonts['normal'].render(f"游戏时间: {game_time//60}分{game_time%60}秒", True, TEXT_COLOR)
        screen.blit(time_text, (550, stats_y))
        
        # 显示鼓励信息
        if self.popped_count > 0:
            if self.popped_count % 10 == 0:
                milestone_text = fonts['normal'].render(f"太棒了！已击中{self.popped_count}个气球！", True, GREEN)
                screen.blit(milestone_text, (SCREEN_WIDTH//2 - milestone_text.get_width()//2, stats_y + 30))
            elif total_attempts > 10 and accuracy > 80:
                skill_text = fonts['normal'].render("专注力很好！保持这个状态！", True, GREEN)
                screen.blit(skill_text, (SCREEN_WIDTH//2 - skill_text.get_width()//2, stats_y + 30))
        
        button_group.draw_all(screen, fonts['normal'])
    
    def draw_balloon(self, screen, balloon):
        """绘制单个气球"""
        x, y = int(balloon["x"]), int(balloon["y"])
        size = balloon["size"]
        color = balloon["color"]
        
        # 绘制气球主体
        pygame.draw.circle(screen, color, (x, y), size)
        
        # 绘制气球高光
        highlight_size = size // 3
        highlight_pos = (x - highlight_size//2, y - highlight_size//2)
        highlight_color = tuple(min(255, c + 80) for c in color)
        pygame.draw.circle(screen, highlight_color, highlight_pos, highlight_size)
        
        # 绘制气球边框
        border_color = tuple(max(0, c - 50) for c in color)
        pygame.draw.circle(screen, border_color, (x, y), size, 2)
        
        # 绘制气球线
        line_start = (x, y + size)
        line_end = (x + random.randint(-3, 3), y + size + 20)
        pygame.draw.line(screen, (100, 100, 100), line_start, line_end, 2)
        
        # 绘制小三角形作为气球结
        triangle_points = [
            (x - 3, y + size + 20),
            (x + 3, y + size + 20),
            (x, y + size + 25)
        ]
        pygame.draw.polygon(screen, (80, 80, 80), triangle_points)
    
    def draw_explosion(self, screen, balloon, progress):
        """绘制爆炸效果"""
        x, y = int(balloon["x"]), int(balloon["y"])
        
        # 爆炸粒子效果
        explosion_radius = balloon["size"] * (1 + progress * 2)
        particle_count = 8
        
        for i in range(particle_count):
            angle = (i / particle_count) * 2 * math.pi
            particle_distance = explosion_radius * progress
            particle_x = x + particle_distance * math.cos(angle)
            particle_y = y + particle_distance * math.sin(angle)
            
            # 粒子大小随时间减小
            particle_size = max(1, int(balloon["size"] * 0.3 * (1 - progress)))
            
            # 粒子颜色逐渐变淡
            alpha = max(0, 255 - int(progress * 255))
            particle_color = (*balloon["color"], alpha)
            
            # 创建带透明度的表面来绘制粒子
            if particle_size > 0:
                particle_surface = pygame.Surface((particle_size * 2, particle_size * 2), pygame.SRCALPHA)
                pygame.draw.circle(particle_surface, particle_color, (particle_size, particle_size), particle_size)
                screen.blit(particle_surface, (particle_x - particle_size, particle_y - particle_size))
        
        # 绘制中心闪光效果
        if progress < 0.3:
            flash_size = int(balloon["size"] * (1 - progress * 3))
            flash_color = (255, 255, 200, int(255 * (1 - progress * 3)))
            flash_surface = pygame.Surface((flash_size * 2, flash_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(flash_surface, flash_color, (flash_size, flash_size), flash_size)
            screen.blit(flash_surface, (x - flash_size, y - flash_size))
    
    def reset(self):
        """重置游戏"""
        self.balloons = []
        self.popped_count = 0
        self.missed_count = 0
        self.game_start_time = time.time()
        self.spawn_timer = 0
        self.spawn_interval = 2.0
        self.generate_initial_balloons()
    
    def get_stats(self):
        """获取游戏统计信息"""
        total_attempts = self.popped_count + self.missed_count
        accuracy = (self.popped_count / total_attempts * 100) if total_attempts > 0 else 0
        game_time = time.time() - self.game_start_time
        
        return {
            "popped": self.popped_count,
            "missed": self.missed_count,
            "accuracy": accuracy,
            "time": game_time,
            "balloons_per_minute": (self.popped_count / game_time * 60) if game_time > 0 else 0
        }