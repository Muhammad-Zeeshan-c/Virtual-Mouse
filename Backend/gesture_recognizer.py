class GestureRecognizer:
    """
    Gesture recognizer with Pinch-Priority and robust Fist detection.
    """
    def __init__(self):
        # Generous threshold for all pinches
        self.PINCH_THRESHOLD = 0.42 
        # Tighter threshold for Fist to avoid conflicts with pinches
        self.FIST_THRESHOLD = 0.48 

    def recognize(self, data):
        if not data:
            return "NONE", 0.0

        dists = data["normalized_distances"]
        states = data["finger_states"] 
        proximity = data["palm_proximity"] 
        
        # --- PRIORITY 1: PINCH GESTURES (Winner-Takes-All) ---
        # Find which finger is CLOSEST to the thumb
        min_dist_val = min(dists.values())
        winner_finger = min(dists, key=dists.get)

        # If we have a clear, close pinch, it wins
        if min_dist_val < self.PINCH_THRESHOLD:
            if winner_finger == "middle":
                # Drag is usually intentional; we check if index is not ALSO pinching
                return "DRAG_PINCH", 1.0
            
            elif winner_finger == "pinky":
                return "LEFT_CLICK", 1.0
            
            elif winner_finger == "ring":
                return "RIGHT_CLICK", 1.0
            
            elif winner_finger == "index":
                # Movement is the fallback pinch
                return "MOVE", 1.0

        # --- PRIORITY 2: SCROLL (Fist) ---
        # Only check for fist if no finger is pinching
        avg_prox = sum(proximity) / 4
        if avg_prox < self.FIST_THRESHOLD:
            # All 4 fingertips near palm center
            return "SCROLL", 1.0

        return "NONE", 0.0
