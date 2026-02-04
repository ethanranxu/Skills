---
name: video-processor
description: A skill for processing videos, including cropping, resizing, and more. It uses a bundled FFmpeg binary for convenience.
---

# Video Processor

This skill provides basic video processing capabilities without requiring a global FFmpeg installation.

## Capabilities

- **Crop**: Crop pixels from any side of the video.

## Usage

Run the Python script directly:

```bash
python scripts/crop_video.py --input <input_path> --output <output_path> --top 50
```

## Options

- `--input`: Path to the input video.
- `--output`: Path to save the cropped video.
- `--top`: Number of pixels to crop from the top (default: 0).
- `--bottom`: Number of pixels to crop from the bottom (default: 0).
- `--left`: Number of pixels to crop from the left (default: 0).
- `--right`: Number of pixels to crop from the right (default: 0).
