# Camera Mouse Project

## Overview

The goal of this project is to create a computer vision system that allows a user to control a computer using only a camera.

The long-term objective is to extend this system into a camera + projector interactive surface.

The project will progress through several stages:

1. Camera input
2. Hand tracking
3. Cursor control
4. Cursor smoothing
5. Gesture recognition
6. Calibration
7. Advanced interaction
8. Projection-based interface


---

# Phase 1 - Camera Input

## Objective

Create a real-time camera processing pipeline.

## Requirements

- Python
- OpenCV
- Webcam

## Tasks

- Connect to webcam
- Capture frames
- Display video stream
- Maintain real-time processing

## Deliverable

A program that displays live camera footage.


---

# Phase 2 - Hand Detection

## Objective

Detect and track a user's hand.

## Technologies

- MediaPipe Hands
- OpenCV

## Tasks

- Detect hand landmarks
- Extract fingertip position
- Display hand skeleton

## Concepts

- Computer vision
- Landmark detection
- Image coordinates

## Deliverable

A program that identifies the index fingertip.


---

# Phase 3 - Cursor Control

## Objective

Move the operating system cursor.

## Tasks

Convert:

Camera coordinates:

(x, y)

into:

Screen coordinates:

(X, Y)


## Technologies

- PyAutoGUI
- pynput


## Deliverable

Moving your finger moves the mouse cursor.


---

# Phase 4 - Cursor Stabilisation

## Problem

Hand tracking produces jitter.

## Solutions

Implement:

- Moving average filtering
- Exponential smoothing
- Kalman filtering


## Deliverable

Smooth and usable cursor movement.


---

# Phase 5 - Click Detection

## Objective

Replace mouse buttons with gestures.


Examples:

Pinch:
- Left click

Two finger pinch:
- Right click

Closed hand:
- Drag


## Deliverable

A complete mouse replacement.


---

# Phase 6 - Calibration

## Objective

Improve accuracy.

## Tasks

- Map camera space to screen space
- Support different camera angles
- Support different resolutions


## Concepts

- Homography
- Perspective transformation


## Deliverable

A calibration wizard.


---

# Phase 7 - Advanced Features

Possible improvements:

- Multiple hand support
- Custom gestures
- Gesture machine learning model
- Voice commands
- Application-specific controls


---

# Phase 8 - Interactive Projection

Final goal:

Replace the computer monitor with a projected interface.

Architecture:

Camera

↓

Hand tracking

↓

Gesture recognition

↓

Projected UI


Applications:

- Smart tables
- Virtual keyboards
- Interactive walls
- Spatial computing interfaces