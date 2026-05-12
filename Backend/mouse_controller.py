import pyautogui
import numpy as np
from utils import SmoothingFilter

class MouseController:
    """
    Advanced mouse controller with screen mapping and boundary safety.
    """
    def __init__(self, w_cam, h_cam, frame_reduction=100, smoothing=0.2):
        self.w_cam = w_cam
        self.h_cam = h_cam
        self.frame_reduction = frame_reduction
        self.w_screen, self.h_screen = pyautogui.size()
        
        # Filters
        self.move_filter = SmoothingFilter(alpha=smoothing)
        self.scroll_filter = SmoothingFilter(alpha=0.5)
        
        pyautogui.FAILSAFE = False
        self.is_dragging = False

    def move(self, x, y):
        """
        Maps camera coordinates to screen and moves cursor with EMA smoothing.
        """
        # 1. Coordinate Mapping (with frame reduction for edge reaching)
        x_mapped = np.interp(x, (self.frame_reduction, self.w_cam - self.frame_reduction), (0, self.w_screen))
        y_mapped = np.interp(y, (self.frame_reduction, self.h_cam - self.frame_reduction), (0, self.h_screen))
        
        # 2. Smoothing
        smoothed = self.move_filter.update([x_mapped, y_mapped])
        
        # 3. Final Screen Mapping
        screen_x = np.clip(smoothed[0], 0, self.w_screen - 1)
        screen_y = np.clip(smoothed[1], 0, self.h_screen - 1)
        
        pyautogui.moveTo(screen_x, screen_y, _pause=False)

    def click(self, button='left'):
        pyautogui.click(button=button)

    def set_drag(self, state):
        if state and not self.is_dragging:
            pyautogui.mouseDown(button='left')
            self.is_dragging = True
        elif not state and self.is_dragging:
            pyautogui.mouseUp(button='left')
            self.is_dragging = False

    def scroll(self, amount):
        """Smooth vertical scrolling."""
        smoothed_amount = self.scroll_filter.update([amount])[0]
        if abs(smoothed_amount) > 5: # Dead-zone
            pyautogui.scroll(int(smoothed_amount))
