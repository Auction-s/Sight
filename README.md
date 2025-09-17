# Sight
# Sight 👁️  
*A Computer Vision Trading Bot Experiment*

## 📌 Overview
**Sight** is an experimental project combining **computer vision (CV)** with automated trading concepts.  
The goal is to explore how AI models can process live visual input (e.g., trading charts, screenshots, or other market visuals) and integrate with a trading strategy for decision-making.

This repository serves as the foundation for experimenting with:
- Real-time object detection (YOLOv5).
- Processing trading chart data visually.
- Automating signal recognition for trading strategies.

---

## 🚀 Features
- Real-time object detection using **YOLOv5**.  
- Scripts for testing detection on screenshots (`test.py`).  
- Environment isolation (`cv_env`) for clean dependency management.  
- Modular project structure for future extension into trading automation.  

---

## 🛠️ Tech Stack
- **Python 3.9+**  
- **YOLOv5** (object detection)  
- **OpenCV** (computer vision)  
- **PyTorch** (deep learning framework)  

---

## ⚡ Setup
Clone the repository:

```bash
git clone https://github.com/Auction-s/Sight.git
cd Sight

python -m venv cv_env
source cv_env\Scripts\activate   # on windows

source cv_env\bin\activate   # on Linux

---
install dependcies
pip install -r requirement



---
## Reflections
This project helped me strengthen my understanding of:
- Using **YOLOv5** and pretrained models for object detection.
- Working with **OpenCV** for realtime image/Video processing
- Strcuturing Pyhon projects with virtual environment and clean dependency management
- Applying computer vision concepts to **Practical use cases** like trading chart analysis

The journey taught me not just how to make the code run, but also how to think about scaling, maintainability, and real-world applicability of AI tools.

