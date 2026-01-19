# FrameExtractor
Capture Frames from Video - Extract frames from video files

**Description**
A Python library to capture frames from video files.

**Features**

* Supports various video file formats (MP4, AVI, MOV, etc.)
* Extracts frames at specified intervals or by frame number
* Saves extracted frames as images (JPEG, PNG)

## Installation

```bash
pip install -r requirements.txt
```

## Usage Examples

### Capture Frames at Specified Interval

```python
from frame_extractor import FrameExtractor

# Create a new FrameExtractor instance
extractor = FrameExtractor('input.mp4', interval=1)  # Extract frames every 1 second

# Start extracting frames
extractor.start()

# Wait for the extraction process to complete
extractor.join()
```

### Capture Frames by Frame Number

```python
from frame_extractor import FrameExtractor

# Create a new FrameExtractor instance
extractor = FrameExtractor('input.mp4', frame_count=100)  # Extract first 100 frames

# Start extracting frames
extractor.start()

# Wait for the extraction process to complete
extractor.join()
```

### Save Frames as Images

```python
from frame_extractor import FrameExtractor

# Create a new FrameExtractor instance
extractor = FrameExtractor('input.mp4', interval=1)

# Extract frames and save them as images
for i, frame in enumerate(extractor):
    if i % 10 == 0:  # Save every 10th frame
        frame.save_image(f'frame_{i}.jpg')
```

Note: Replace `'input.mp4'` with your video file path.

This library is designed to be flexible and easy to use. Refer to the [FrameExtractor documentation](./doc/frame_extractor.md) for more information on using this library.