"""
填色游戏
通过点击图形进行填色，帮助放松和专注
"""

import pygame
import random
import math
from config import *

class ColoringGame:
    """填色游戏类"""
    
    def __init__(self):
        self.shapes = []
        self.color_palette = [
            (255, 182, 193), (255, 160, 122), (255, 218, 185), (240, 230, 140),
            (152, 251, 152), (175, 238, 238), (221, 160, 221), (255, 192, 203),
            (255, 165, 0), (255, 20, 147), (0, 191, 255), (50, 205, 50),
            (255, 105, 180), (255, 69, 0), (138, 43, 226), (255, 215, 0)
        ]
        self.current_color = self.color_palette[0]
        self.filled_count = 0
        self.generate_shapes()
        
    def generate_shapes(self):
        """生成随机图形"""
        self.shapes = []
        shape_types = ["circle", "square", "triangle", "star", "heart", "diamond"]
        
        for i in range(35):
            size = random.randint(25, 70)
            x = random.randint(size + 20, SCREEN_WIDTH - size - 20)
            y = random.randint(150, SCREEN_HEIGHT - size - 80)
            
            # 确保图形不重叠
            attempts = 0
            while attempts < 10:
                overlap = False
                for existing_shape in self.shapes:
                    distance = math.sqrt((x - existing_shape["x"])**2 + (y - existing_shape["y"])**2)
                    if distance < (size + existing_shape["size"]) * 0.8:
                        overlap = True
                        break
                
                if not overlap:
                    break
                    
                x = random.randint(size + 20, SCREEN_WIDTH - size - 20)
                y = random.randint(150, SCREEN_HEIGHT - size - 80)
                attempts += 1
            
            shape = {
                "x": x, "y": y, "size": size,
                "type": random.choice(shape_types),
                "filled": False,
                "color": (220, 220, 220),  # 默认灰色
                "border_color": (180, 180, 180)
            }
            self.shapes.append(shape)
    
    def handle_click(self, pos):
        """处理点击事件"""
        for shape in self.shapes:
            if self.point_in_shape(pos, shape):
                if not shape["filled"]:
                    shape["filled"] = True
                    shape["color"] = self.current_color
                    shape["border_color"] = tuple(max(0, c - 50) for c in self.current_color)
                    self.filled_count += 1
                    return True
        return False
    
    def point_in_shape(self, pos, shape):
        """检查点是否在图形内"""
        x, y = pos
        sx, sy = shape["x"], shape["y"]
        size = shape["size"]
        
        if shape["type"] == "circle":
            return math.sqrt((x - sx)**2 + (y - sy)**2) <= size
        elif shape["type"] == "square":
            return (sx - size//2 <= x <= sx + size//2 and 
                   sy - size//2 <= y <= sy + size//2)
        elif shape["type"] in ["triangle", "star", "heart", "diamond"]:
            # 简化为圆形碰撞检测
            return math.sqrt((x - sx)**2 + (y - sy)**2) <= size * 0.8
        
        return False
    
    def draw(self, screen, fonts, button_group):
        """绘制填色游戏界面"""
        screen.fill(BACKGROUND)
        
        title = fonts['heading'].render("填色游戏", True, ACCENT)
        screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 20))
        
        instruction = fonts['normal'].render("点击图形进行填色 - 创建您自己的放松图案", True, TEXT_COLOR)
        screen.blit(instruction, (SCREEN_WIDTH//2 - instruction.get_width()//2, 60))
        
        # 绘制颜色选择器
        palette_y = 100
        palette_start_x = SCREEN_WIDTH//2 - len(self.color_palette) * 25
        
        for i, color in enumerate(self.color_palette):
            color_rect = pygame.Rect(palette_start_x + i * 50, palette_y, 40, 40)
            pygame.draw.rect(screen, color, color_rect, border_radius=5)
            
            if color == self.current_color:
                pygame.draw.rect(screen, ACCENT, color_rect, width=3, border_radius=5)
            else:
                pygame.draw.rect(screen, (100, 100, 100), color_rect, width=2, border_radius=5)
            
            # 检查颜色选择点击
            if pygame.mouse.get_pressed()[0]:
                mouse_pos = pygame.mouse.get_pos()
                if color_rect.collidepoint(mouse_pos):
                    self.current_color = color
        
        # 绘制图形
        for shape in self.shapes:
            self.draw_shape(screen, shape)
        
        # 绘制进度信息
        progress_text = fonts['normal'].render(f"已填色: {self.filled_count}/{len(self.shapes)}", True, TEXT_COLOR)
        screen.blit(progress_text, (50, SCREEN_HEIGHT - 60))
        
        completion_percentage = (self.filled_count / len(self.shapes)) * 100
        percentage_text = fonts['normal'].render(f"完成度: {completion_percentage:.1f}%", True, TEXT_COLOR)
        screen.blit(percentage_text, (250, SCREEN_HEIGHT - 60))
        
        # 显示鼓励信息
        if completion_percentage >= 100:
            congrats = fonts['heading'].render("恭喜完成！您创造了一幅美丽的作品！", True, GREEN)
            screen.blit(congrats, (SCREEN_WIDTH//2 - congrats.get_width()//2, SCREEN_HEIGHT - 100))
        elif completion_percentage >= 75:
            encourage = fonts['normal'].render("做得很好！快要完成了！", True, GREEN)
            screen.blit(encourage, (450, SCREEN_HEIGHT - 60))
        elif completion_percentage >= 50:
            encourage = fonts['normal'].render("继续加油！已经完成一半了！", True, YELLOW)
            screen.blit(encourage, (450, SCREEN_HEIGHT - 60))
        
        button_group.draw_all(screen, fonts['normal'])
    
    def draw_shape(self, screen, shape):
        """绘制单个图形"""
        x, y = shape["x"], shape["y"]
        size = shape["size"]
        color = shape["color"]
        border_color = shape["border_color"]
        
        if shape["type"] == "circle":
            pygame.draw.circle(screen, color, (x, y), size)
            pygame.draw.circle(screen, border_color, (x, y), size, 3)
            
        elif shape["type"] == "square":
            rect = pygame.Rect(x - size//2, y - size//2, size, size)
            pygame.draw.rect(screen, color, rect, border_radius=8)
            pygame.draw.rect(screen, border_color, rect, width=3, border_radius=8)
            
        elif shape["type"] == "triangle":
            points = [
                (x, y - size//2),
                (x - size//2, y + size//2),
                (x + size//2, y + size//2)
            ]
            pygame.draw.polygon(screen, color, points)
            pygame.draw.polygon(screen, border_color, points, width=3)
            
        elif shape["type"] == "star":
            points = []
            for i in range(10):
                angle = math.pi/2 + i * math.pi/5
                radius = size if i % 2 == 0 else size//2
                px = x + radius * math.cos(angle)
                py = y - radius * math.sin(angle)
                points.append((px, py))
            pygame.draw.polygon(screen, color, points)
            pygame.draw.polygon(screen, border_color, points, width=3)
            
        elif shape["type"] == "heart":
            # 简化的心形，使用两个圆和一个三角形
            heart_size = size // 2
            # 左半心
            pygame.draw.circle(screen, color, (x - heart_size//2, y - heart_size//2), heart_size//2)
            # 右半心
            pygame.draw.circle(screen, color, (x + heart_size//2, y - heart_size//2), heart_size//2)
            # 下半部分
            points = [(x - heart_size, y), (x + heart_size, y), (x, y + heart_size)]
            pygame.draw.polygon(screen, color, points)
            
        elif shape["type"] == "diamond":
            points = [
                (x, y - size//2),  # 上
                (x + size//2, y),  # 右
                (x, y + size//2),  # 下
                (x - size//2, y)   # 左
            ]
            pygame.draw.polygon(screen, color, points)
            pygame.draw.polygon(screen, border_color, points, width=3)
    
    def reset(self):
        """重置游戏"""
        self.filled_count = 0
        self.current_color = self.color_palette[0]
        self.generate_shapes()