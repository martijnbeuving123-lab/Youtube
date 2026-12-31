"""YouTube copy of a finished film in 1440p. It adds no detail; YouTube usually gives uploads above 1080p a better codec, so grain and dark scenes break up less.

    python3 tools/master_1440.py videos/<slug>/out/<slug>.mp4      # writes <slug>_1440.mp4 next to it

Creators report this, YouTube does not promise it: an experiment. The 1080p file stays the one for Facebook and the fallback.
"""
import subprocess, sys
src = sys.argv[1]; out = src[:-4] + "_1440.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-stats", "-y", "-i", src, "-vf", "scale=2560:1440:flags=lanczos", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-maxrate", "20M", "-bufsize", "40M",
                "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
print(out)
