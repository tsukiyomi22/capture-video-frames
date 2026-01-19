import cv2
from typing import Optional
import os

def extract_frames(video_file: str, output_dir: str) -> None:
    """
    Extract frames from a video file and save them to a directory.

    Args:
        video_file (str): Path to the video file.
        output_dir (str): Directory where extracted frames will be saved.

    Raises:
        FileNotFoundError: If the video file does not exist.
        ValueError: If the output directory is empty or does not exist.
    """

    # Check if video file exists
    if not os.path.exists(video_file):
        raise FileNotFoundError(f"Video file '{video_file}' not found.")

    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir) and output_dir:
        try:
            os.makedirs(output_dir)
        except OSError as e:
            print(f"Failed to create output directory: {e}")
            return

    # Check if output directory is empty
    if len(os.listdir(output_dir)) == 0:
        raise ValueError("Output directory cannot be empty.")

    # Open video file using OpenCV
    cap = cv2.VideoCapture(video_file)

    # Get frame rate and get the total number of frames
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    # Extract frames and save them to output directory
    for i in range(total_frames):
        ret, frame = cap.read()
        if not ret:
            break

        # Save frame with timestamp as filename
        timestamp = f"{i:06d}"
        cv2.imwrite(os.path.join(output_dir, f"frame_{timestamp}.jpg"), frame)

    # Release video capture object
    cap.release()

def main() -> None:
    """
    Main entry point for the script.
    """

    if __name__ == "__main__":
        import argparse

        parser = argparse.ArgumentParser(description="Extract frames from a video file.")
        parser.add_argument("video_file", help="Path to the video file.")
        parser.add_argument("-o", "--output_dir", default="./frames", help="Output directory for extracted frames.")

        args = parser.parse_args()

        try:
            extract_frames(args.video_file, args.output_dir)
            print(f"Frames extracted successfully. Saved to '{args.output_dir}'.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()