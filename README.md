# Real-Time Road Lane, Crosswalk & Person Detection on Raspberry Pi

## Author & Publication

**Author:** Samyak Shah  

This project and its methodology are described in my research paper:  
*“Realtime Road Lane Detection”*, published in **IRJET**, Vol. 9, Issue 5, May 2022.  
([Read Paper – IRJET V9I5488](https://www.irjet.net/archives/V9/i5/IRJET-V9I5488.pdf))

---

## Overview

This project implements a **real-time driver assistance system** that runs completely on a **Raspberry Pi 3** using **Ubuntu 22.04 LTS lightweight Linux OS**.  

The system includes:  
- **Lane detection** (illumination-invariant, based on IRJET method).  
- **Crosswalk detection** (zebra crossing recognition).  
- **Pedestrian detection** (TensorFlow models optimized for Pi).  
- **UI module** (Python GUI for visualization and feedback).  

It provides **visual overlays** and **audible alerts** to the driver. All computation runs locally on Raspberry Pi without cloud dependency.

---

## Repository Structure

```
Road_Lane_Detection/
├─ Crosswalk Detection/
│  ├─ zebra_crossing_detection.py        # Zebra crossing detection
│  ├─ tensorflow_human_detection.py      # TensorFlow person detection
│  ├─ graph/
│  │  ├─ crosswalk_frozen_inference_graph.pb
│  │  └─ person_frozen_inference_graph.pb
│  ├─ Demo1.mp4
│  ├─ Demo2.mp4
│  ├─ test1.jpg
│  ├─ test2.jpg
│  ├─ 18.jpg
│  ├─ Crosswalk.mp3                      # Alert sound
│  └─ (other sample assets)
│
├─ Road Lane Detection/
│  ├─ road_lane_detection.py             # Main lane detection logic
│  ├─ 1.mp4
│  ├─ 2.mp4
│  ├─ a.mp4                              # Sample test videos
│
├─ UI/
│  ├─ Main Page.py                       # Main GUI interface
│  ├─ lane_detection.py                   # Lane detection integration for UI
│  ├─ lane.py                             # Supporting lane detection functions
│  ├─ road_sign_detection.py              # Road sign detection (UI extension)
│  ├─ zebra_detection.py                  # Zebra detection integration in UI
│  ├─ Result.py                           # Result display page
│  ├─ Instruction.txt                     # User guide text
│  ├─ graph/
│  │  ├─ crosswalk_frozen_inference_graph.pb
│  │  └─ person_frozen_inference_graph.pb
│  ├─ one.jpg
│  ├─ two.jpg
│  ├─ three.jpg
│  ├─ four.jpg
│
├─ README.md
├─ .gitignore
└─ Research Paper Road Lane Detection System.pdf   # IRJET paper
```

---

## Modules

### 1. Road Lane Detection
- Implemented in `Road Lane Detection/road_lane_detection.py`.  
- Pipeline:
  - Convert frame to grayscale and darken for illumination invariance.  
  - Apply HLS masking (yellow & white lanes).  
  - Gaussian blur + Canny edge detection.  
  - Region of Interest masking (static/dynamic).  
  - Hough Transform for lane line detection.  
  - Cluster and overlay left/right lane boundaries.  

### 2. Crosswalk Detection
- Implemented in `Crosswalk Detection/zebra_crossing_detection.py`.  
- Detects zebra crossing patterns via stripe analysis and edge features.  
- Plays **Crosswalk.mp3** alert when a crosswalk is detected.  
- Uses TensorFlow inference graphs for crosswalk and person detection (`graph/` folder).

### 3. Person (Pedestrian) Detection
- Implemented in `Crosswalk Detection/tensorflow_human_detection.py`.  
- Loads lightweight **TensorFlow frozen inference graph** (`person_frozen_inference_graph.pb`).  
- Highlights pedestrians and issues driver warnings.  
- Optimized for Raspberry Pi with TensorFlow Lite / frozen models.

### 4. UI Module
- Located in `UI/`.  
- `Main Page.py` launches a GUI integrating lane, crosswalk, and person detection.  
- Displays processed frames, alerts, and detection overlays.  
- `Result.py` and other UI scripts handle visual results.  
- Includes support for road sign and zebra detection directly in the interface.

---

## Deployment on Raspberry Pi

- We deployed on **Raspberry Pi 3** running **Ubuntu 22.04 LTS lightweight Linux OS**.  
- Python 3 and required libraries were installed directly on the Pi.  
- Users must **set up their own Raspberry Pi** with Ubuntu 22.04 LTS or another lightweight Linux variant.  
- Ensure camera drivers are configured and Python3 + pip are available.  

---

## Dependencies

Core libraries required (install via `pip3 install ...`):
- `opencv-python`  
- `numpy`  
- `tensorflow` or `tflite-runtime` (for inference graphs)  
- `pygame` (for audio alerts)  
- `tkinter` or `PyQt` (for GUI depending on code configuration)  

---

## Running the Modules

**Lane Detection:**  
`python3 "Road Lane Detection/road_lane_detection.py"`

**Crosswalk Detection:**  
`python3 "Crosswalk Detection/zebra_crossing_detection.py"`

**Pedestrian Detection (TensorFlow):**  
`python3 "Crosswalk Detection/tensorflow_human_detection.py"`

**Full UI System:**  
`python3 "UI/Main Page.py"`

---

## Troubleshooting

- **Low FPS on Raspberry Pi** → Lower frame resolution or switch to TensorFlow Lite.  
- **No camera feed** → Verify Pi Camera drivers and permissions.  
- **High false positives in crosswalk detection** → Adjust thresholding in zebra crossing script.  
- **Pedestrian detection too slow** → Use smaller model or reduce image size.  

---

## Future Enhancements

- Add perspective transform for curved lanes.  
- Improve road sign detection with optimized DNNs.  
- Expand UI for dashboard-style telemetry.  
- Integrate with vehicle CAN bus for real-world deployment.  

---

## Conclusion

This project delivers a **fully onboard Advanced Driver Assistance System (ADAS)** on Raspberry Pi 3. It integrates real-time lane detection, crosswalk detection, pedestrian detection, and a visual UI with alerts. Running on **Ubuntu 22.04 LTS lightweight Linux**, it achieves ~30 FPS performance and reliable detection under varying lighting conditions, as detailed in the IRJET paper authored by Samyak Shah.

---
