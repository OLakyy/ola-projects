# Video specs — honest reporting

Rules used across OLa's AI short-film work:

1. Always report **requested vs delivered** specs.
2. Native generation is typically 720×1280 / 1280×720 at 24fps, ~10s.
3. 4K / 60fps files are **conversions** (upscale + frame interpolation),
   never described as native capture.
4. Clips longer than ~10s are spliced segments; splice points are named.

## Conversion commands (ffmpeg)

Upscale + 60fps:

```bash
ffmpeg -i input.mp4 -vf "scale=3840:2160:flags=lanczos,fps=60"   -c:v libx264 -crf 18 -c:a copy output-4k60fps.mp4
```

Verify delivered specs before sharing:

```bash
ffprobe -v error -select_streams v:0   -show_entries stream=width,height,r_frame_rate,duration   -of default=noprint_wrappers=1 output.mp4
```
