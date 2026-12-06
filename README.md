<h1 align="center">🤖 Robot Chotu</h1>

<p align="center">
  <b>A small semi-humanoid companion robot with animated OLED eyes, servo-driven arms and an AI brain over the web.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Type-Companion%20Robot-8A2BE2?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/n8n-AI%20Workflow-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" />
  <img src="https://img.shields.io/badge/3D%20Printed-FF6F00?style=for-the-badge" />
</p>

<p align="center">
  <img src="images/chotu.jpg" width="45%" alt="Robot Chotu" />
  &nbsp;
  <img src="images/chotu-2.jpg" width="45%" alt="Robot Chotu close-up" />
</p>

---

## 📖 About

**Chotu** ("little one") is a small semi-humanoid robot built to be a robot companion. It has a 3D-printed body, servo-driven arms, a wheeled base and an expressive face made of OLED displays.

Chotu doesn't run an AI model on board. Instead it sends **what it sees (an image) and what it hears (text)** to an AI workflow over HTTP, and speaks back the answer. That keeps the robot cheap and simple while the "brain" can be upgraded at any time on the server.

## ✨ Features

- 🦾 **Multi-servo arm and head control** using PWM
- 👀 **Animated OLED eyes** for expressions
- 🧠 **AI over the web** — sends images + text to an n8n webhook and speaks the reply
- 🖨️ **Custom 3D-printed** chassis, head and arms
- 🛞 Wheeled base for moving around

## 🧩 How it works

```mermaid
flowchart LR
    A[🎤 Voice / 📷 Camera] --> B[Robot Chotu]
    B -- "HTTP POST<br/>text + image" --> C[n8n webhook]
    C --> D[LLM / Vision AI]
    D --> C
    C -- "reply text" --> B
    B --> E[🔊 Speaks reply]
    B --> F[👀 OLED expression<br/>🦾 servo gesture]
```

## 🔧 Hardware

| Part | Purpose |
|---|---|
| Microcontroller (ESP32 / Arduino) | Servo, display and sensor control |
| Servo motors | Arms and head movement |
| OLED displays (I²C) | Animated eyes |
| DC motors + driver | Wheeled base |
| 3D-printed parts | Body, head and arms |

## 📁 Project structure

```
robot-chotu/
├── code/
│   ├── makerequest.py   # Sends text + image to the AI webhook and prints the reply
│   └── test_image.png   # Sample image for testing
└── images/              # Photos of the robot
```

## 🚀 Try the AI request

```bash
pip install requests
cd code
# Edit the url in makerequest.py to point to your own n8n webhook
python makerequest.py
```

The script sends a `multipart/form-data` POST with:

| Field | Value |
|---|---|
| `text` | What the user said, e.g. `"What is your name?"` |
| `image` | A camera frame (PNG/JPG) |

The webhook replies with the text Chotu should say.

## 🛣️ Roadmap

- [ ] On-board camera streaming
- [ ] Wake-word detection
- [ ] More facial expressions and gestures linked to the AI's mood

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/K-Mahabub"><b>Mahabub Alam</b></a> ·
  <a href="https://mdmahabub.com">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/mdmahabub-alam">LinkedIn</a>
</p>
