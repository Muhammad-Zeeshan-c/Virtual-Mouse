import cv2
import numpy as np
import time

class SmoothingFilter:
    """
    Exponential Moving Average (EMA) and Velocity Damping filter.
    """
    def __init__(self, alpha=0.3):
        self.alpha = alpha
        self.prev_val = None

    def update(self, val):
        if self.prev_val is None:
            self.prev_val = val
            return val
        
        smoothed_val = self.alpha * np.array(val) + (1 - self.alpha) * np.array(self.prev_val)
        self.prev_val = smoothed_val
        return smoothed_val

class GestureDebugger:
    """
    Professional HUD overlay with real-time performance metrics and gesture state visualization.
    """
    def __init__(self):
        self.colors = {
            "MOVE": (0, 255, 0),         # Green
            "LEFT_CLICK": (255, 0, 0),   # Blue
            "RIGHT_CLICK": (0, 0, 255),  # Red
            "DRAG": (0, 255, 255),       # Yellow
            "SCROLL": (255, 0, 255),     # Magenta
            "PAUSE": (100, 100, 100),    # Gray
            "NONE": (50, 50, 50)
        }

    def draw_hud(self, img, fps, gesture, confidence, status_dict):
        h, w, _ = img.shape
        
        # UI Panel Background
        overlay = img.copy()
        cv2.rectangle(overlay, (10, 10), (320, 260), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, img, 0.3, 0, img)

        # 1. Performance Section
        cv2.putText(img, f"FPS: {int(fps)}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # 2. Gesture Section
        color = self.colors.get(gesture, (255, 255, 255))
        cv2.putText(img, f"GESTURE: {gesture}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        
        # Confidence Bar
        cv2.putText(img, "CONF:", (20, 115), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        bar_width = int(200 * confidence)
        cv2.rectangle(img, (80, 100), (280, 120), (50, 50, 50), -1)
        cv2.rectangle(img, (80, 100), (80 + bar_width, 120), color, -1)

        # 3. Hand Status Section
        hand_detected = status_dict.get("hand_detected", False)
        dot_color = (0, 255, 0) if hand_detected else (0, 0, 255)
        cv2.circle(img, (30, 150), 10, dot_color, -1)
        cv2.putText(img, "TRACKING ACTIVE" if hand_detected else "SEARCHING...", (55, 157), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

        # 4. Mode Specific Indicators
        if status_dict.get("is_dragging", False):
            cv2.putText(img, "● DRAG MODE ACTIVE", (20, 190), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        if status_dict.get("pinch_dist"):
            cv2.putText(img, f"Pinch Dist: {status_dict['pinch_dist']:.2f}", (20, 220), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

        # 5. Palm Center Marker
        if status_dict.get("palm_center"):
            px, py = status_dict["palm_center"]
            cv2.drawMarker(img, (int(px), int(py)), (255, 255, 255), cv2.MARKER_CROSS, 20, 2)

    def draw_skeleton(self, img, lm_list):
        if not lm_list:
            return
        
        # Define finger connections
        connections = [
            (0,1), (1,2), (2,3), (3,4), # Thumb
            (0,5), (5,6), (6,7), (7,8), # Index
            (0,9), (9,10), (10,11), (11,12), # Middle
            (0,13), (13,14), (14,15), (15,16), # Ring
            (0,17), (17,18), (18,19), (19,20), # Pinky
            (5,9), (9,13), (13,17), (0,17), (0,5) # Palm base
        ]
        
        for p1, p2 in connections:
            pt1 = (lm_list[p1][1], lm_list[p1][2])
            pt2 = (lm_list[p2][1], lm_list[p2][2])
            cv2.line(img, pt1, pt2, (200, 200, 200), 1)

        for lm in lm_list:
            cv2.circle(img, (lm[1], lm[2]), 3, (255, 0, 255), -1)
