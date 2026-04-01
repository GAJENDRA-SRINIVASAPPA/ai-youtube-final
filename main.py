#!/usr/bin/env python3
"""
YouTube Viral Content Automation System

This system automatically:
1. Fetches trending topics from multiple sources
2. Generates viral scripts with AI
3. Creates voice narration
4. Builds videos with stock footage
5. Adds subtitles
6. Generates viral titles and thumbnails
7. Uploads to YouTube automatically

100% Original Content - Fully Monetizable
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    from src.automation_manager import main
    main()

# Made with Bob
