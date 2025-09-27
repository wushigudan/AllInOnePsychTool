"""
按钮组件
提供可重用的按钮UI组件
"""

import pygame
from config import BUTTON_COLOR, BUTTON_HOVER, LIGHT_ACCENT, LIGHT_TEXT

class Button:
    """按钮类"""
    
    def __init__(self, x, y, width, height, text, action=None, font=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.hovered = False
        self.font = font
        
    def draw(self, surface, font=None):
        """绘制按钮"""
        if font is None:
            font = self.font
            
        color = BUTTON_HOVER if self.hovered else BUTTON_COLOR
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, LIGHT_ACCENT, self.rect, width=2, border_radius=10)
        
        if font:
            text_surf = font.render(self.text, True, LIGHT_TEXT)
            text_rect = text_surf.get_rect(center=self.rect.center)
            surface.blit(text_surf, text_rect)
        
    def check_hover(self, pos):
        """检查鼠标悬停"""
        self.hovered = self.rect.collidepoint(pos)
        
    def handle_event(self, event):
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.hovered and self.action:
                self.action()
                return True
        return False

class ButtonGroup:
    """按钮组管理器"""
    
    def __init__(self):
        self.buttons = []
    
    def add_button(self, button):
        """添加按钮"""
        self.buttons.append(button)
    
    def add_buttons(self, buttons):
        """批量添加按钮"""
        self.buttons.extend(buttons)
    
    def clear(self):
        """清空所有按钮"""
        self.buttons.clear()
    
    def check_hover(self, pos):
        """检查所有按钮的悬停状态"""
        for button in self.buttons:
            button.check_hover(pos)
    
    def handle_event(self, event):
        """处理所有按钮的事件"""
        for button in self.buttons:
            if button.handle_event(event):
                return True
        return False
    
    def draw_all(self, surface, font=None):
        """绘制所有按钮"""
        for button in self.buttons:
            button.draw(surface, font)