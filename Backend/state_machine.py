import time

class GestureStateMachine:
    """
    Handles gesture transitions and timing-sensitive actions like Double Clicking.
    """
    def __init__(self):
        self.is_dragging = False
        self.pinch_start_time = 0
        self.last_click_time = 0
        self.last_left_click_timestamp = 0
        
        # Sticky Drag Properties
        self.drag_none_frames = 0
        self.MAX_NONE_FRAMES = 5 
        
        # Continuous Scroll State
        self.scroll_anchor_y = None
        self.SCROLL_THRESHOLD = 35 
        
        # Thresholds
        self.DRAG_HOLD_TIME = 0.3
        self.CLICK_COOLDOWN = 0.2 # Lowered to allow fast double clicks
        self.DOUBLE_CLICK_THRESHOLD = 0.45 # 450ms window
        
        self.current_state = "NONE"

    def update(self, raw_gesture, confidence, current_y=None):
        now = time.time()
        
        # --- STICKY DRAG ---
        if raw_gesture == "DRAG_PINCH":
            self.drag_none_frames = 0
            if not self.pinch_start_time: self.pinch_start_time = now
            if not self.is_dragging and (now - self.pinch_start_time) > self.DRAG_HOLD_TIME:
                self.is_dragging = True
                return "DRAG_START", 1.0
            if self.is_dragging: return "DRAG_HOLD", 1.0
            return "NONE", 0.0

        if self.is_dragging:
            self.drag_none_frames += 1
            if self.drag_none_frames >= self.MAX_NONE_FRAMES:
                self.is_dragging = False
                self.pinch_start_time = 0
                self.drag_none_frames = 0
                return "DRAG_STOP", 1.0
            return "DRAG_HOLD", 1.0

        if not self.is_dragging: self.pinch_start_time = 0

        # --- JOYSTICK SCROLL ---
        if raw_gesture == "SCROLL":
            if self.scroll_anchor_y is None and current_y is not None:
                self.scroll_anchor_y = current_y
            if self.scroll_anchor_y is not None and current_y is not None:
                diff = self.scroll_anchor_y - current_y
                if diff > self.SCROLL_THRESHOLD: return "SCROLL_UP", 1.0
                elif diff < -self.SCROLL_THRESHOLD: return "SCROLL_DOWN", 1.0
                return "SCROLL_IDLE", 1.0
        else:
            self.scroll_anchor_y = None

        # --- CLICKS WITH DOUBLE CLICK SUPPORT ---
        if raw_gesture == "LEFT_CLICK":
            if (now - self.last_click_time) > self.CLICK_COOLDOWN:
                # Check for double click
                is_double = (now - self.last_left_click_timestamp) < self.DOUBLE_CLICK_THRESHOLD
                self.last_click_time = now
                
                if is_double:
                    self.last_left_click_timestamp = 0 # Reset to prevent triple-as-double
                    return "LEFT_DOUBLE_CLICK", 1.0
                else:
                    self.last_left_click_timestamp = now
                    return "LEFT_CLICK", 1.0
            return "NONE", 0.0

        if raw_gesture == "RIGHT_CLICK":
            if (now - self.last_click_time) > self.CLICK_COOLDOWN:
                self.last_click_time = now
                return "RIGHT_CLICK", 1.0
            return "NONE", 0.0

        # --- MOVE ---
        if raw_gesture == "MOVE":
            return raw_gesture, confidence

        return "NONE", 0.0
