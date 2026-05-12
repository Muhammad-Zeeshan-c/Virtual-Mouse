<div align="center">

  <!-- Logo / Banner -->
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=32&pause=1000&color=00B4D8&center=true&vCenter=true&width=600&lines=Virtual+Mouse+Control+System;Touchless+HCI+via+Computer+Vision" alt="Typing SVG" />

  <br/>

  <!-- Badges -->
  ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10%2B-0097A7?style=for-the-badge&logo=google&logoColor=white)
  ![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
  ![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)
  ![TailwindCSS](https://img.shields.io/badge/TailwindCSS-V4-38BDF8?style=for-the-badge&logo=tailwindcss&logoColor=white)
  ![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)

  <br/><br/>

  <strong>A production-grade, touchless mouse replacement powered by real-time hand gesture recognition.</strong><br/>
  No hardware. No contact. Just your hand and a webcam.

  <br/><br/>

</div>

---

## ✨ Overview

The **Virtual Mouse Control System** translates natural hand gestures captured by a standard webcam into precise OS-level mouse events. It achieves **< 15 ms** latency at **28–32 FPS** using a six-layer modular pipeline built on MediaPipe, OpenCV, and PyAutoGUI — paired with a live React dashboard for real-time monitoring and configuration.

---

## 🎮 Gesture Reference

| Action | Hand Gesture | How It Works |
|:---|:---|:---|
| 🖱️ **Move Cursor** | Index + Thumb Pinch | Pinch and move hand to control cursor |
| 👆 **Left Click** | Pinky + Thumb Pinch | Quick pinch to click |
| ✌️ **Double Click** | Two Pinky Pinches (< 450ms) | Rapid double-pinch to open files/folders |
| 🖱️ **Right Click** | Ring + Thumb Pinch | Quick pinch for context menu |
| ✊ **Drag & Drop** | Middle + Thumb Hold (≥ 0.3s) | Hold to grab, open hand to drop |
| 📜 **Scroll** | Closed Fist + Tilt | Move fist up/down to scroll continuously |

> 💡 **Works from any angle** — palm-front, palm-back, curved, or mid-motion.

---

## 🏗️ Architecture

```
Webcam Frame
    │
    ▼
HandTracker          → MediaPipe 21-point landmark detection
    │
    ▼
LandmarkProcessor    → Segment-ratio geometry (orientation-invariant)
    │
    ▼
GestureRecognizer    → Winner-Takes-All classification
    │
    ▼
GestureStateMachine  → Sticky Drag · Double-Click · Joystick Scroll
    │
    ▼
MouseController      → EMA-smoothed coordinate mapping → OS Events
    │
    ▼
WebSocket Server     → Real-time sync with React Dashboard
```

---

## 🛠️ Tech Stack

### Backend (Controller Engine)
| Library | Role |
|:---|:---|
| **Python 3.10+** | Core application logic |
| **MediaPipe** | 21-point hand landmark detection |
| **OpenCV** | Webcam capture & frame processing |
| **PyAutoGUI** | System-level mouse event execution |
| **FastAPI + Uvicorn** | Async WebSocket server |

### Frontend (Dashboard)
| Library | Role |
|:---|:---|
| **React 18** | Component-based UI |
| **Vite 5** | Ultra-fast build & dev server |
| **TailwindCSS V4** | Utility-first styling |
| **Lucide React** | Icon library |

---

## 🚀 Quick Start

### Option 1 — One-Click Launch (Windows)
```bash
# Just double-click or run in terminal:
start.bat
```
This opens both the frontend dashboard and backend controller in separate windows automatically.

---

### Option 2 — Manual Setup

#### Prerequisites
- Python 3.10+
- Node.js 18+

#### Step 1 — Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Step 2 — Install Frontend Dependencies
```bash
cd frontend
npm install
```

#### Step 3 — Start the Backend
```bash
cd Backend
py main.py
```

#### Step 4 — Start the Frontend (new terminal)
```bash
cd frontend
npm run dev
```

Open **http://localhost:5173** in your browser for the live dashboard.

---

## 📁 Project Structure

```
AI-Virtual-Mouse/
├── Backend/                  # Python controller engine
│   ├── main.py               # Application entry point
│   ├── hand_tracker.py       # MediaPipe landmark detection
│   ├── landmark_processor.py # Geometry & normalization
│   ├── gesture_recognizer.py # Winner-Takes-All classifier
│   ├── state_machine.py      # Temporal state logic
│   ├── mouse_controller.py   # EMA smoothing & OS events
│   ├── server.py             # FastAPI WebSocket server
│   └── hand_landmarker.task  # MediaPipe model file
│
├── frontend/                 # React dashboard
│   ├── src/
│   │   ├── App.jsx           # Main dashboard component
│   │   └── index.css         # TailwindCSS V4 styles
│   └── package.json
│
├── documentation/
│   ├── Project_Report.docx   # Full academic report
│   └── student_manual.md     # Technical reference
│
├── requirements.txt          # Python dependencies
├── start.bat                 # One-click launcher
└── README.md
```

---

## ⚙️ Key Engineering Features

- **Orientation-Invariant Tracking** — Segment-ratio geometry works regardless of palm direction
- **Winner-Takes-All Classification** — Only one gesture fires per frame; no conflicts
- **Sticky Drag (5-frame buffer)** — Prevents accidental drops during fast hand movement
- **Joystick-Mode Scroll** — Continuous scrolling by holding fist position; no repetitive motion
- **Double-Click Detection** — Two rapid pinky-pinches within 450 ms window
- **EMA Cursor Smoothing** — Exponential Moving Average eliminates micro-jitter
- **Dual-Input Dashboard** — Toggles respond to both virtual and physical mouse

---

## 🎓 Team

| Name | Roll Number |
|:---|:---|
| **Muhammad Zeeshan** | FA24-BSE-098 |
| **Sheikh Mateen** | FA24-BSE-152 |

*COMSATS University Islamabad, Lahore Campus — Department of Computer Science*

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

<div align="center">
  <sub>Built for precision, engineered for natural interaction.</sub>
</div>
