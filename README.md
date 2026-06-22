# Video Evidence Validation Pipeline (VEVP)

A high-accuracy video-to-structured-text validation tool designed for grading and technical audit of student FYP presentations. This tool extracts on-screen evidence (slides, code, UI) to cross-validate claims made in project essays.

## 🚀 Key Features

- **DRM-Safe Transcoding**: Leverages `yt-dlp` with Node.js runtime support to bypass common video delivery restrictions.
- **Smart Frame Extraction**: High-precision frame sampling (`fps=1/4`) via `imageio-ffmpeg`.
- **Deduplicated OCR**: Utilizes `rapidocr-onnxruntime` with a Jaccard-based similarity filter (>0.7) to eliminate redundant frames and capture unique technical content.
- **Structured Output**: Organizes raw images and consolidated OCR text into student-specific directories for easy auditing.

## 🛠️ Tech Stack

- **CLI**: [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- **OCR Engine**: [RapidOCR](https://github.com/RapidAI/RapidOCR)
- **Video Processing**: [imageio-ffmpeg](https://pypi.org/project/imageio-ffmpeg/)
- **Analysis**: Jaccard similarity-based deduplication

## 📋 Prerequisites

```powershell
# Python environment
pip install yt-dlp imageio-ffmpeg rapidocr-onnxruntime

# Node.js (Required for yt-dlp JS runtime support)
# Ensure 'node' is in your PATH
```

## 📖 Usage

The pipeline is implemented in [cli/pipeline.py](cli/pipeline.py).

### 1. Basic Validation
Run the pipeline against a specific student's video URL:

```powershell
py cli/pipeline.py --url "https://video.uow.edu/v/12345" --name "15_GOU_YUHAN"
```

### 2. Output Structure
The tool generates a workspace directory in `tmp/`:

```text
tmp/15_GOU_YUHAN/
├── frames/            # Extracted technical slides (deduplicated)
│   ├── frame_0001.jpg
│   └── ...
└── ocr_summary.txt    # Consolidated OCR evidence for essay validation
```

### 3. Integrated Grading Workflow
Use the `ocr_summary.txt` to verify specific technical claims:
- **Sandbox Limits**: Verify Docker CPU/RAM on-screen specs.
- **API Models**: Identify exact model strings (e.g., `DeepSeek-V4-Pro`) mentioned in code or slides.
- **Metrics**: Validate ROI and performance numbers against presentation graphs.

## ⚖️ License
Internal use only FYP Evaluation.

---
*Developed by GitHub Copilot for automating FYP validation.*
