# 🏙️ CIVIS AI | Urban Intelligence v4.0

A premium, visually stunning 3D Smart City simulation platform. Build, analyze, and optimize urban environments with real-time metrics and an integrated AI assistant.

![CIVIS AI Screenshot](https://raw.githubusercontent.com/Anushreerraut/Smartcity/main/screenshot_placeholder.png) *(Note: Add your actual screenshot here!)*

## ✨ Features

### 🎮 Immersive 3D Experience
- **Three.js Engine**: High-performance 3D rendering with soft shadows, atmospheric fog, and dynamic lighting.
- **Isometric Perspectives**: Sleek, cinematic camera angles with smooth pan/zoom controls.
- **Micro-Animations**: Real-time "slide-up" entrance animations for newly generated urban districts.

### 🏛️ Advanced Urban Zoning
- **Residential**: Cozy housing districts with pitched roofs.
- **Commercial**: Sleek, multi-tiered glass skyscrapers.
- **Industrial**: High-detail factories with smokestacks and metallic storage tanks.
- **Parks/Greenery**: Lush parks with procedurally placed trees.
- **Transit Hubs**: Glowing futuristic beacons that act as economic multipliers.

### 📊 Real-Time Analytics Dashboard
- **Glassmorphism UI**: High-end translucent interface with metallic accents.
- **Sustainability Metrics**: Live calculation of environmental health based on green-to-industrial ratios.
- **Economic Intelligence**: Track ROI and Net Revenue impact dynamically.
- **CO2 Monitoring**: Real-time assessment of city carbon footprint.

### 🤖 CIVIS AI Assistant
- **Integrated Bot**: A helpful AI companion accessible via a built-in terminal.
- **Context-Aware**: Understands your current city stats and provides planning advice.
- **Learning Module**: Ask about zoning logic, ROI tips, or sustainability improvements.

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.8+
- Modern Web Browser (Chrome/Edge/Safari/Firefox)

### 2. Implementation

#### Clone the Repository
```bash
git clone https://github.com/Anushreerraut/Smartcity.git
cd Smartcity
```

#### Start the Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt  # Or: pip install fastapi uvicorn pydantic
uvicorn main:app --reload --port 8000
```

#### Start the Frontend (Static Server)
```bash
cd ../frontend
# Using Python's built-in server
python -m http.server 8001
```

### 3. Usage
Navigate to `http://localhost:8001` to start your simulation. Adjust the **Population**, **Green Ratio**, and **Area** parameters, then hit `GENERATE_CITY_TOPOLOGY`.

---

## 🛠️ Architecture
- **Frontend**: Three.js, Vanilla CSS3 (Glassmorphism), JavaScript (ES6+).
- **Backend**: FastAPI (Python), Procedural Generation Algorithms.
- **AI Bot**: Custom rule-based NLP response engine.

---

## 📝 License
Built by **Anushree Raut**. All rights reserved.
