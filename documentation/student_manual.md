# Virtual Mouse Engineering: Technical Manual

This manual provides a detailed technical overview of the Virtual Mouse architecture, designed for engineers and students interested in computer vision, human-computer interaction (HCI), and system automation.

---

## 1. System Architecture

The application is built on a modular, priority-based architecture to ensure low latency and high reliability.

### Core Modules:
1.  **Hand Tracking Engine**: High-fidelity detection of 21 landmark points.
2.  **Landmark Processor**: Geometric normalization using segment-ratios for orientation invariance.
3.  **Gesture Engine**: A priority-based recognition system using a "Winner-Takes-All" model.
4.  **State Machine**: Manages temporal logic, sticky states (Drag), and continuous actions (Joystick Scroll).
5.  **Execution Controller**: Maps virtual coordinates to system resolution and executes hardware-level interrupts.

```mermaid
graph TD
    A[Webcam Feed] --> B[Landmark Detection]
    B --> C[Geometry Normalization]
    C --> D[Gesture Recognition]
    D --> E[State Machine Logic]
    E --> F[System Mouse Events]
    F --> G[OS Interaction]
```

---

## 2. Geometry & Normalization

To ensure the system works regardless of hand distance or orientation, we use **Segment-Ratio Normalization**.

Instead of raw pixel distances, we calculate the length of finger segments relative to the **Palm Width** (distance between landmarks 5 and 17). This makes the system "Palm-Front" and "Palm-Back" invariant.

### Finger State Detection:
A finger is considered "Extended" if the direct distance from the MCP (knuckle) to the Tip is > 70% of the combined length of its internal segments.

---

## 3. Advanced Gesture Logic

The engine uses a **Winner-Takes-All** strategy to prevent gesture conflicts.

### Gesture Mapping:
- **Move Cursor**: Index + Thumb Pinch.
- **Left Click**: Pinky + Thumb Pinch (Single & Double click support).
- **Right Click**: Ring + Thumb Pinch.
- **Drag & Drop**: Middle + Thumb Pinch (Hold for 0.3s to grab).
- **Joystick Scroll**: Closed Fist.

### Continuous Joystick Scroll:
When a fist is detected, the system sets an **Anchor Point**.
- Moving the fist **Above** the anchor triggers continuous upward scrolling.
* Moving the fist **Below** the anchor triggers continuous downward scrolling.
* This allows for effortless navigation of long documents without repetitive hand motion.

---

## 4. Stability & Reliability

### Sticky Drag Logic:
To prevent accidental "drops" while moving items, the state machine implements a **5-frame jitter buffer**. If tracking is momentarily lost during a drag, the system stays in the "Hold" state until a definitive "Open Hand" is detected.

### Exponential Smoothing:
Cursor movement is smoothed using an **Exponential Moving Average (EMA)** filter:
`NewPos = (Alpha * Target) + ((1 - Alpha) * Previous)`
This eliminates micro-shaking while maintaining responsive tracking.

---

## 5. Dashboard Integration

The project features a modern control center built with **React** and **TailwindCSS V4**.
- **Performance Monitoring**: Real-time FPS and latency tracking.
- **Dynamic Configuration**: Adjust sensitivity and toggle input modes on the fly.
- **Status HUD**: Visual confirmation of active gestures and detection confidence.

---

## 6. Development & Extension

The modular codebase is designed for extensibility:
- **Custom Gestures**: New patterns can be added to `GestureRecognizer` without affecting core tracking.
- **3D Interaction**: Proximity scores can be mapped to Z-axis depth for 3D spatial control.

---
*Precision Engineered for Natural Interaction.*
