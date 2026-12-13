"""Finds your hands, your body and your finger snaps in a clip.

Uses Google's MediaPipe (Apache-2.0, github.com/google-ai-edge/mediapipe):
- Hand Landmarker: 21 points per hand, so words can sit on your palm or pop from your fingertip.
- Selfie Segmenter: cuts you out WITHOUT an empty plate, so text can go behind you on any shot.
The two model files (8 MB) download once to ~/.cache/visual-hooks the first time an effect needs them.
"""
import os
import subprocess
import sys
import urllib.request

import cv2
import numpy as np

MODELS = {
    "hand": "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
    "selfie": "https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite",
}
CACHE = os.path.expanduser("~/.cache/visual-hooks")


def _mp():
    try:
        import mediapipe as mp
        return mp
    except ImportError:
        sys.exit("This effect needs MediaPipe. Run once:  pip install mediapipe")


def _model(name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, os.path.basename(MODELS[name]))
    if not os.path.exists(path):
        print(f"Downloading the {name} model once ({MODELS[name].split('/')[-1]})...")
        try:
            urllib.request.urlretrieve(MODELS[name], path + ".part")
            os.replace(path + ".part", path)
        except OSError as e:
            sys.exit(f"Could not download the {name} model: {e}. Check your internet and try again.")
    return path


class Hands:
    """hands(frame, t) -> list of dicts: pts (21x2 px), palm (x, y), size (px), open (bool), tip (x, y), angle (deg)."""

    def __init__(self):
        mp = _mp()
        v = mp.tasks.vision
        self.mp = mp
        self.det = v.HandLandmarker.create_from_options(v.HandLandmarkerOptions(
            base_options=mp.tasks.BaseOptions(model_asset_path=_model("hand")),
            running_mode=v.RunningMode.VIDEO, num_hands=2,
            min_hand_detection_confidence=0.4, min_tracking_confidence=0.4))
        self.last_ms = -1
        import atexit
        atexit.register(self.close)

    def close(self):
        if self.det is not None:
            try:
                self.det.close()
            except Exception:
                pass
            self.det = None

    def __call__(self, frame, t):
        ms = max(self.last_ms + 1, int(t * 1000))
        self.last_ms = ms
        img = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        res = self.det.detect_for_video(img, ms)
        h, w = frame.shape[:2]
        out = []
        for lm in res.hand_landmarks:
            p = np.array([[q.x * w, q.y * h] for q in lm], np.float32)
            palm = p[[0, 5, 9, 13, 17]].mean(axis=0)
            size = float(np.linalg.norm(p[0] - p[9]))           # wrist to middle knuckle
            # open = fingertips are far from the wrist compared with their knuckles
            ext = [np.linalg.norm(p[tip] - p[0]) > 1.25 * np.linalg.norm(p[k] - p[0])
                   for tip, k in ((8, 5), (12, 9), (16, 13), (20, 17))]
            up = p[9] - p[0]
            width = float(np.linalg.norm(p[5] - p[17]))
            facing = width > 0.45 * size                # palm turned to the lens, not side-on (praying hands)
            upright = p[9][1] < p[0][1] - 0.3 * size    # fingers above the wrist, not flat on a table
            out.append({"pts": p, "palm": palm, "size": size, "open": sum(ext) >= 3 and facing and upright,
                        "tip": p[8],
                        "pointing": ext[0] and sum(ext[1:]) <= 1,
                        "angle": float(np.degrees(np.arctan2(up[0], -up[1])))})
        return out


class Person:
    """person(frame) -> float mask 0..1 of you. Uses the empty plate when given (sharpest), else MediaPipe."""

    def __init__(self, plate=None, thresh=28):
        self.plate, self.thresh, self.seg = plate, thresh, None
        if plate is None:
            mp = _mp()
            v = mp.tasks.vision
            self.mp = mp
            self.seg = v.ImageSegmenter.create_from_options(v.ImageSegmenterOptions(
                base_options=mp.tasks.BaseOptions(model_asset_path=_model("selfie")),
                running_mode=v.RunningMode.IMAGE, output_confidence_masks=True))
            import atexit
            atexit.register(self.close)

    def close(self):
        if self.seg is not None:
            try:
                self.seg.close()
            except Exception:
                pass
            self.seg = None

    def __call__(self, frame):
        if self.plate is not None:
            from common import person_mask
            return person_mask(frame, self.plate, self.thresh)
        small = cv2.resize(frame, (frame.shape[1] // 2, frame.shape[0] // 2))
        img = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=cv2.cvtColor(small, cv2.COLOR_BGR2RGB))
        m = self.seg.segment(img).confidence_masks[0].numpy_view()
        m = cv2.resize(m.astype(np.float32), (frame.shape[1], frame.shape[0]))
        m = np.clip((m - 0.35) / 0.3, 0, 1)
        return cv2.GaussianBlur(m, (0, 0), 2.5)


def audio_peaks(path, start=0.0, end=None, sr=16000):
    """Times (s, from `start`) of sharp sounds: finger snaps, claps, slams. Loudest first."""
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.3f}"] + (["-t", f"{end - start:.3f}"] if end else []) + \
          ["-i", path, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    if not raw:
        return []
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    x = np.diff(x, prepend=0)                                       # high-pass: snaps are clicks
    hop = sr // 100
    env = np.sqrt(np.convolve(x * x, np.ones(hop) / hop, "same"))[::hop]
    base = np.convolve(env, np.ones(50) / 50, "same") + 1e-4        # 0.5 s local average
    score = env / base
    peaks = [i for i in range(1, len(score) - 1)
             if score[i] > 6 and score[i] >= score[i - 1] and score[i] >= score[i + 1]]
    peaks.sort(key=lambda i: -env[i])
    picked = []
    for i in peaks:
        if all(abs(i - j) > 30 for j in picked):
            picked.append(i)
    return [i / 100 for i in picked]


def find_snap(path, start=0.0, end=None, label="snap"):
    p = audio_peaks(path, start, end)
    if not p:
        sys.exit(f"Could not hear a {label} in {path}. Give the second yourself with --at.")
    print(f"Heard the {label} at {p[0]:.2f}s.")
    return p[0]
