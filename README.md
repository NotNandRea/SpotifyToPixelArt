# 🎵 Spotify Pixel Display
**A Raspberry Pi project that turns your Spotify album covers into live 16×16 pixel art on a NeoPixel matrix.**

Spotify Pixel Display is a Python script that continuously monitors your currently playing track on Spotify, downloads the album artwork, pixelates it to 16×16, and displays it in real time on a NeoPixel LED matrix.  
The project was originally built as an artistic experiment and as a way to learn Python, REST APIs, and LED control on embedded devices.

> **Note:** This project was originally written in 2023 and does not strictly follow modern best practices.  
> It was created mainly for experimentation and learning, but it works reliably for its intended purpose.

---

## 💡 Inspiration

This project was **genuinely inspired** by the idea behind [ryanwa18/spotipi](https://github.com/ryanwa18/spotipi).  
I didn’t reuse code or replicate the same tooling:  
- I implemented the **entire Spotify authentication flow manually**, without depending on the libraries used in that project.  
- I used a **NeoPixel 16×16 matrix**, rather than the hardware setup used in Spotipi.  
- The pixel processing pipeline and LED mapping were built from scratch.

The goal was **not** to copy or reproduce someone else’s work, but to explore the concept, learn by building everything myself, from the implementation of the api to the linking of the electronics, and experiment with a personal interpretation of the idea just to have fun.

---

## 🎥 Demo Video

You can see the project running on real hardware here:

👉 **https://youtube.com/shorts/uB8ubTG0S3g?feature=share**

---

## ✨ Features

- Fetches the currently playing Spotify track in real time  
- Downloads the album artwork automatically  
- Enhances contrast and pixelates the image to **16×16**  
- Maps the 256 pixel colors to a NeoPixel LED matrix  
- Updates instantly when the track changes  
- Clears the matrix when no music is playing  
- Handles Spotify access token refreshing

---

## 🧰 Hardware Requirements

- Raspberry Pi **Zero W**, or **Raspberry Pi 4** (tested)  
- **WS2812B 16×16 RGB LED matrix**, fully compatible with the Adafruit NeoPixel library  
- Suitable external power supply for the LED matrix  
- *(Optional)* **3D-printed enclosure:**  
  I used and printed the STL model from this project →  
  https://github.com/bitluni/PicoWMatrixSceenShare

---

## 🔐 Environment Variables

Set the following environment variables using the credentials from your **Spotify Developer Dashboard**:

```bash
export SPOTIFY_CLIENT_ID="your_client_id"
export SPOTIFY_CLIENT_SECRET="your_client_secret"
export SPOTIFY_REDIRECT_URI="your_redirect_uri"
```

## 📜 Configuration
 
Make sure to register your Redirect URI in the Spotify Developer Dashboard.
Go to your app → Edit Settings → Redirect URIs and add the same value you set in SPOTIFY_REDIRECT_URI.
