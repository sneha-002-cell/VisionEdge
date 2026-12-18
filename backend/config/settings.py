import os

# ==========================
# VisionEdge Configuration
# ==========================

# Detect deployment environment
IS_RENDER = os.getenv("RENDER", "").lower() == "true"


# ==========================
# VIDEO SOURCE
# ==========================

# Local development:
# 0 = Laptop webcam

# Render deployment:
# None = Browser-based webcam frames

if IS_RENDER:
    VIDEO_SOURCE = None
else:
    VIDEO_SOURCE = 0


# ==========================
# AI DETECTION
# ==========================

CONFIDENCE_THRESHOLD = 0.5


# ==========================
# ANALYTICS
# ==========================

COUNTING_LINE_Y = 400


# ==========================
# DISPLAY
# ==========================

WINDOW_NAME = "VisionEdge AI Analytics"