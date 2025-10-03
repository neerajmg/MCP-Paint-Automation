# Helper script to minimize VS Code and run the agent
import pyautogui
import time
import subprocess
import os

print("🎬 PREPARING FOR DEMO...")
print("=" * 70)

# Minimize current window (VS Code)
print("1. Minimizing VS Code...")
pyautogui.hotkey('win', 'down')
time.sleep(1)

# Set API key and run agent
print("2. Setting up environment...")
# Note: Set ANTHROPIC_API_KEY environment variable before running
if 'ANTHROPIC_API_KEY' not in os.environ:
    print("⚠️  Please set ANTHROPIC_API_KEY environment variable first!")
    exit(1)

print("3. Running agent in 2 seconds...")
print("   DON'T TOUCH MOUSE OR KEYBOARD!")
print("=" * 70)
time.sleep(2)

# Run the agent
subprocess.run(['python', 'agentic_paint.py'])

print("\n" + "=" * 70)
print("✅ DONE! Check Paint for the drawing!")
print("=" * 70)
