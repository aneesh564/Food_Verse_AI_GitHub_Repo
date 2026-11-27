import io
import cv2
import numpy as np
from PIL import Image
from app.services.ai_service import ask_images

SYSTEM = ("You are a cautious observer of visible kitchen practices, not a health inspector. "
          "Do not identify people. Do not infer unseen actions or certify compliance.")
def extract_frames(video: bytes, max_frames: int = 6) -> list[bytes]:
    arr = np.frombuffer(video, dtype=np.uint8)
    capture = cv2.VideoCapture()
    # Decode from a temporary in-memory buffer through OpenCV's image sequence support
    # is not portable; write to a temporary file for common mp4/webm formats.
    import tempfile, os
    suffix = ".mp4"
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as f:
        f.write(video)
        path = f.name
    frames = []
    try:
        cap = cv2.VideoCapture(path)
        if not cap.isOpened():
            raise ValueError("Could not read this video. Try MP4 encoded with H.264.")
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total <= 0:
            total = max_frames
        positions = np.linspace(0, max(total - 1, 0), min(max_frames, total), dtype=int)
        for pos in positions:
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(pos))
            ok, frame = cap.read()
            if ok:
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                image = Image.fromarray(rgb)
                buf = io.BytesIO()
                image.thumbnail((768, 768))
                image.save(buf, format="JPEG", quality=75)
                frames.append(buf.getvalue())
        cap.release()
    finally:
        os.unlink(path)
    if not frames:
        raise ValueError("No readable frames found in the uploaded video.")
    return frames

def analyze_hygiene(video: bytes) -> dict:
    frames = extract_frames(video)
    result = ask_images(
        SYSTEM,
        "Review these sampled video frames for visible food-handling and kitchen-hygiene cues. "
        "Report only what is visibly supported: handwashing evidence, gloves where relevant, "
        "hair restraint, separation of raw and ready-to-eat foods, clean work surfaces, and "
        "food storage/handling cues. For each, say observed / not observed / unclear. "
        "Do not treat absence in a sampled frame as proof of non-compliance. End with a "
        "clear statement that this is not an inspection or certification.",
        frames
    )
    return {
        "mode": "AI-assisted" if result else "Demo",
        "frames_reviewed": len(frames),
        "result": result or (
            f"Demo mode: {len(frames)} video frames were extracted successfully. "
            "Configure OPENAI_API_KEY to enable AI review of visible hygiene cues. "
            "This prototype does not certify restaurant hygiene."
        )
    }
