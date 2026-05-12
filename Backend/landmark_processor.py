import math
import numpy as np

class LandmarkProcessor:
    """
    Advanced geometry processor using segment-ratios and palm-proximity.
    """
    def __init__(self):
        self.palm_width = 1.0
        self.palm_center = (0, 0)

    def process(self, lm_list):
        if not lm_list:
            return None
        
        # 1. Palm Width
        x5, y5 = lm_list[5][1], lm_list[5][2]
        x17, y17 = lm_list[17][1], lm_list[17][2]
        self.palm_width = math.sqrt((x17 - x5)**2 + (y17 - y5)**2)
        if self.palm_width < 10: self.palm_width = 100.0

        # 2. Palm Center (MCP Center)
        mcp_ids = [5, 9, 13, 17]
        self.palm_center = (
            sum(lm_list[i][1] for i in mcp_ids) / 4,
            sum(lm_list[i][2] for i in mcp_ids) / 4
        )

        return {
            "palm_width": self.palm_width,
            "palm_center": self.palm_center,
            "finger_states": self.get_finger_states(lm_list),
            "normalized_distances": self.get_normalized_distances(lm_list),
            "palm_proximity": self.get_palm_proximity(lm_list)
        }

    def _dist_pts(self, p1, p2):
        return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

    def get_finger_states(self, lm_list):
        finger_configs = [
            {"mcp": 5, "pip": 6, "tip": 8},
            {"mcp": 9, "pip": 10, "tip": 12},
            {"mcp": 13, "pip": 14, "tip": 16},
            {"mcp": 17, "pip": 18, "tip": 20}
        ]
        states = []
        for f in finger_configs:
            mcp = (lm_list[f["mcp"]][1], lm_list[f["mcp"]][2])
            pip = (lm_list[f["pip"]][1], lm_list[f["pip"]][2])
            tip = (lm_list[f["tip"]][1], lm_list[f["tip"]][2])
            
            segment_sum = self._dist_pts(mcp, pip) + self._dist_pts(pip, tip)
            direct_dist = self._dist_pts(mcp, tip)
            states.append(direct_dist > segment_sum * 0.70) # Relaxed to 0.70
        
        # Thumb state
        thumb_tip = (lm_list[4][1], lm_list[4][2])
        index_mcp = (lm_list[5][1], lm_list[5][2])
        states.insert(0, self._dist_pts(thumb_tip, index_mcp) > self.palm_width * 0.6)
        
        return states

    def get_normalized_distances(self, lm_list):
        distances = {}
        thumb_tip = (lm_list[4][1], lm_list[4][2])
        tips = {"index": 8, "middle": 12, "ring": 16, "pinky": 20}
        for name, idx in tips.items():
            tip_pos = (lm_list[idx][1], lm_list[idx][2])
            distances[name] = self._dist_pts(tip_pos, thumb_tip) / self.palm_width
        return distances

    def get_palm_proximity(self, lm_list):
        """Calculates distance from each fingertip to the palm center."""
        tips = [8, 12, 16, 20]
        proximity = []
        for idx in tips:
            tip_pos = (lm_list[idx][1], lm_list[idx][2])
            proximity.append(self._dist_pts(tip_pos, self.palm_center) / self.palm_width)
        return proximity
