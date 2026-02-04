import subprocess
import argparse
import os
import sys

# Constants for FFmpeg path
FFMPEG_PATH = r"c:\Users\RX\Documents\开发测试\Skills\matrix-montage\node_modules\@remotion\compositor-win32-x64-msvc\ffmpeg.exe"

def crop_video(input_path, output_path, top=0, bottom=0, left=0, right=0):
    """
    Crops the video using FFmpeg.
    The crop filter syntax is: crop=w:h:x:y
    w = total_width - left_crop - right_crop
    h = total_height - top_crop - bottom_crop
    x = left_crop
    y = top_crop
    """
    if not os.path.exists(FFMPEG_PATH):
        print(f"Error: FFmpeg binary not found at {FFMPEG_PATH}")
        sys.exit(1)

    if not os.path.exists(input_path):
        print(f"Error: Input video not found at {input_path}")
        sys.exit(1)

    # Get video dimensions first to calculate width and height
    cmd_info = [
        FFMPEG_PATH, "-i", input_path, "-hide_banner"
    ]
    # We'll use a simpler approach: use FFmpeg's ability to reference in_w and in_h
    # crop=in_w-left-right:in_h-top-bottom:left:top
    
    crop_filter = f"crop=in_w-{left}-{right}:in_h-{top}-{bottom}:{left}:{top}"
    
    cmd = [
        FFMPEG_PATH,
        "-i", input_path,
        "-vf", crop_filter,
        "-c:a", "copy",  # Copy audio without re-encoding
        output_path,
        "-y" # Overwrite output if exists
    ]

    print(f"Executing: {' '.join(cmd)}")
    try:
        subprocess.run(cmd, check=True)
        print(f"Success! Cropped video saved to {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"Error during video cropping: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Crop a video using FFmpeg.")
    parser.get_default = lambda name: 0 # Default to 0 if not provided
    parser.add_argument("--input", required=True, help="Input video path")
    parser.add_argument("--output", required=True, help="Output video path")
    parser.add_argument("--top", type=int, default=0, help="Pixels to crop from top")
    parser.add_argument("--bottom", type=int, default=0, help="Pixels to crop from bottom")
    parser.add_argument("--left", type=int, default=0, help="Pixels to crop from left")
    parser.add_argument("--right", type=int, default=0, help="Pixels to crop from right")

    args = parser.parse_args()
    crop_video(args.input, args.output, args.top, args.bottom, args.left, args.right)
