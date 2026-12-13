---
name: zoom
description: Punch-in zooms, slow push-ins and pull-backs for Jani's (@builtbyjani) talking-head Reels, landing on her emphasis words and keeping her face in the safe zone. Use for emphasis, energy, reactions and quiet emotional pushes, or when someone says zoom, punch-in, push in, pull back. Always allowed for every department.
---

# /zoom

## Rules
- **Punch-in:** 108-115% on the emphasis word (instant cut or a 3-frame ease), back to 100% on the next sentence.
  About one per 4-6 s; lists can punch on each item.
- **Slow push-in:** 100→103-106% across an emotional line (faith, grief, confession) instead of punch-ins.
- **Pull-back reveal:** 108→100% on a last line, or digital zoom-out from a 4K wide take.
- Her face (eyes) always stays inside the safe zone after zooming; never zoom so far the picture softens (stay ≤
  115% on 1080p sources; 4K sources can go further).
- Don't stack a zoom on top of a cut-out effect or a transition in the same moment.

## Steps
1. Find emphasis words: loudest words from the remotion-ffmpeg-skill, or
   `ffmpeg -i talk.mov -af astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level -f null -`
   and the script's marked keywords.
2. Punch-in (example, 112% centred on the face from 3.2 s to 4.6 s):
   `ffmpeg -i in.mp4 -vf "scale=w='iw*if(between(t,3.2,4.6),1.12,1)':h='ih*if(between(t,3.2,4.6),1.12,1)':eval=frame,crop=1080:1920" -c:a copy out.mp4`
   (tested Nov 28: zooms in only between 3.2 s and 4.6 s, output stays 1080x1920; crop alone can't change size
   mid-clip, so scale with eval=frame does the zoom and crop keeps it centred)
   (or do zooms in Remotion with scale + easing for smooth moves).
3. Check every zoom frame: face sharp, eyes in the safe zone, captions not covering her face.
