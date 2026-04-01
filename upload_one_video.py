#!/usr/bin/env python3
"""
Quick script to generate and upload one video immediately
"""
import os
import sys
import subprocess

# Set environment variables from GitHub secrets (you'll need to set these)
required_vars = [
    'OPENAI_API_KEY',
    'YOUTUBE_CLIENT_ID', 
    'YOUTUBE_CLIENT_SECRET',
    'YOUTUBE_REFRESH_TOKEN',
    'PEXELS_API_KEY',
    'PIXABAY_API_KEY'
]

print("🎬 Quick Video Upload Script")
print("=" * 50)

# Check if .env file exists
if os.path.exists('.env'):
    print("✅ Found .env file, loading environment variables...")
    from dotenv import load_dotenv
    load_dotenv()
else:
    print("⚠️  No .env file found. Make sure environment variables are set!")

# Verify required variables
missing = []
for var in required_vars:
    if not os.getenv(var):
        missing.append(var)

if missing:
    print(f"\n❌ Missing required environment variables:")
    for var in missing:
        print(f"   - {var}")
    print("\nPlease set these in your .env file or environment.")
    sys.exit(1)

print("✅ All required environment variables are set")
print("\n🎥 Generating video...")
print("   Duration: 3-10 minutes")
print("   Type: Professional quality")
print("   Upload: Immediate\n")

# Run the automation manager
cmd = [
    sys.executable, '-m', 'src.automation_manager',
    '--video-type', 'normal',
    '--duration', '180-600',
    '--force-upload'
]

try:
    result = subprocess.run(cmd, check=True, capture_output=False, text=True)
    print("\n✅ Video generated and uploaded successfully!")
except subprocess.CalledProcessError as e:
    print(f"\n❌ Error: {e}")
    sys.exit(1)
except KeyboardInterrupt:
    print("\n\n⚠️  Interrupted by user")
    sys.exit(1)

# Made with Bob
