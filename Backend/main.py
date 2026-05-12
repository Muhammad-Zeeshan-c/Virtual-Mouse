import cv2
import time
import threading
from hand_tracker import HandTracker
from landmark_processor import LandmarkProcessor
from gesture_recognizer import GestureRecognizer
from state_machine import GestureStateMachine
from mouse_controller import MouseController
from utils import GestureDebugger
from server import server_instance, start_server

def main():
    # 0. Start API Server
    threading.Thread(target=start_server, daemon=True).start()

    # 1. Initialize Webcam
    w_cam, h_cam = 640, 480
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, w_cam)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h_cam)

    # 2. Initialize Core Engine
    tracker = HandTracker(max_hands=1, detection_con=0.8, track_con=0.8)
    processor = LandmarkProcessor()
    recognizer = GestureRecognizer()
    state_machine = GestureStateMachine()
    mouse = MouseController(w_cam, h_cam)
    debugger = GestureDebugger()
    
    prev_time = 0
    prev_hand_y = 0

    print("Virtual Mouse System Initialized...")

    while True:
        # A. Sync Settings
        mouse.move_filter.alpha = server_instance.settings["smoothing"] / 10.0
        
        # B. Capture Frame
        success, img = cap.read()
        if not success: break
        img = cv2.flip(img, 1)

        # C. Process Hand Data
        img = tracker.find_hands(img, draw=False)
        lm_list = tracker.get_landmarks(img)
        
        gesture = "NONE"
        confidence = 0.0
        status_info = {"hand_detected": len(lm_list) > 0}

        if len(lm_list) != 0:
            # 1. Geometry Calculations
            data = processor.process(lm_list)
            status_info.update({
                "palm_center": data["palm_center"],
                "pinch_dist": data["normalized_distances"]["index"],
                "fist_score": sum(data["palm_proximity"]) / 4
            })

            # Debugging info in console
            print(f"\rActive: {gesture:<15} Fist Score: {status_info['fist_score']:.2f}", end="")

            # 2. Recognition & Priority
            raw_gesture, raw_conf = recognizer.recognize(data)
            gesture, confidence = state_machine.update(raw_gesture, raw_conf, data["palm_center"][1])
            status_info["is_dragging"] = state_machine.is_dragging
            
            # 3. Execution Logic
            # Midpoint for movement
            tx, ty = lm_list[4][1], lm_list[4][2]
            ix, iy = lm_list[8][1], lm_list[8][2]
            mid_x, mid_y = (tx + ix) / 2, (ty + iy) / 2

            if gesture == "MOVE" or gesture == "DRAG_HOLD":
                mouse.move(mid_x, mid_y)
            
            elif gesture == "DRAG_START":
                mouse.set_drag(True)
                mouse.move(mid_x, mid_y)
            
            elif gesture == "DRAG_STOP":
                mouse.set_drag(False)
            
            elif gesture == "LEFT_CLICK":
                mouse.click('left')
            
            elif gesture == "LEFT_DOUBLE_CLICK":
                mouse.click('left')
                time.sleep(0.05)
                mouse.click('left')
            
            elif gesture == "RIGHT_CLICK":
                mouse.click('right')
            
            elif gesture.startswith("SCROLL"):
                if gesture == "SCROLL_UP":
                    mouse.scroll(30)
                elif gesture == "SCROLL_DOWN":
                    mouse.scroll(-30)

            # 4. Debug Overlay
            debugger.draw_skeleton(img, lm_list)
            debugger.draw_hud(img, server_instance.status["fps"], gesture, confidence, status_info)
        else:
            state_machine.update("NONE", 0)
            mouse.set_drag(False)
            debugger.draw_hud(img, server_instance.status["fps"], "NONE", 0, status_info)
            prev_hand_y = 0

        # D. Performance Tracking
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else 0
        prev_time = curr_time
        server_instance.status.update({"fps": int(fps), "gesture": gesture})

        # E. Display
        cv2.imshow("Virtual Mouse Controller", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
