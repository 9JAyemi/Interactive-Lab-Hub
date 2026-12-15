# Smart Mirror 

**Group Members** - Alina Patel (ap2599), Pallavi Srinivas (ps2269), Abiola Bolaji (ab3394), Pallavi Khanna (pk633)

<p align="center">
  <img width="750" alt="final_mirror" src="https://github.com/user-attachments/assets/ba27d42e-f6ff-4aa4-b149-567336ecc1cb" />
</p>

[Videos and photos](https://drive.google.com/drive/u/1/folders/1SEagicwPIRUX_nD0GHPg3xZEtwYYLoWU)

## Table of Contents

1. [Overview](#overview)
2. [Ideation](#ideation)
3. [Plan](#plan)
4. [Design Process](#design-process)
   1. [Storyboarding](#1-storyboarding)
   2. [Creating the Visuals](#2-creating-the-visuals)
   3. [Making the Pi Interactive](#3-making-the-pi-interactive)
   4. [Creating the Mirror Frame](#4-creating-the-mirror-frame)
   5. [Adding the LEDs](#5-adding-the-leds)
5. [The Final Product](#the-final-product)
6. [How to Rebuild and Run It](#how-to-rebuild-and-run-it)
7. [Iteration](#iteration)
8. [User Testing](#user-testing)
10. [Reflections and Future Directions](#reflections-and-future-directions)
11. [Group Work Distribution](#group-work-distribution)
12. [Personal Reflection](#personal-reflection)
13. [Other Resources](#other-resources)

## Overview

We created a smart mirror that encourages users to practice self-care through three modes: Confident, Calm, and Stretch.

#### 1. Confident Mode
Confident Mode presents users with affirmations to recite out loud and advances to the next affirmation only after the user repeats the current one.

#### 2. Calm Mode
Calm Mode guides users through box breathing exercises.

#### 3. Stretch Mode
Stretch Mode provides guided stretches and encourages users to take a break and move their bodies.

Users can access these modes by performing different hand gestures in front of the mirror’s camera. To make the interactions more intuitive, we incorporated LED lights around the mirror’s frame to provide visual feedback. These lights flash or change colors in response to the user's gestures, indicating that the mirror has recognized their input and is transitioning to the next screen.

## Ideation

Prior to building anything or starting the design process, our first step was to identify the interactive device that we wanted to build. We came up with two potential option:

**Interactive Coffee Table:** Coffee table with interactive features that promote socialization and community within large groups of people in a party setting

- **Problem:** Cliques form easily in party settings, with people gravitating towards those they may be familiar with and not expanding their circles and meeting new people
- **Approach:** Games prove to be fool proof way to foster connection and community between people and promote comfortability
- **Idea:** Coffee table that has games to bring in groups of people (who are using the table)

**Interactive Affirmations Mirror:** A smart mirror that has two modes: confident and calm.

_Interface:_ water lilies floating by the bottom of the mirror (tabletop arch mirror) that either begin to bloom (open) as the user moves through the interaction, or closes. There would be an LED outline on the outside of the mirror that gradually glows brighter or darker/into a different color depending on the mode.

  - **Mode 1: Confident**
    - The mirror displays one affirmation at a time and invites the user to say it aloud twice. Voice detection could register each repetition, with a touch or button option if voice sensing is unreliable.
    - As the user completes about 5–7 affirmations, the water lilies gradually open and the mirror’s warm pink or golden outline grows brighter.
    - At the end, the pond reaches its fullest bloom and the mirror gives a brief, encouraging message.
  - **Mode 2: Calm**
    - The mirror guides the user through a few slow breathing cycles, with a simple cue for when to inhale, hold, and exhale.
    - The user follows the cues at their own pace. As the session continues, the outline light gradually softens and dims from blueish-purple lights to no light, while the pond becomes still and the lilies gently close.
    - The scene can shift toward a quieter, nighttime look, with subtle stars or fireflies, then end with a gentle prompt to wind down or return to their day.

<p align="center">
  <img width="600" alt="Screenshot" src="https://github.com/user-attachments/assets/9bda2624-e86f-4ab5-93b9-bdd1cf21b24a" />
</p>


After doing some research for both of these devices and concepts, we decided to go with the interactive affirmations mirror because the scope of this concept was more defined and it focused on one theme versus the interactive coffee table as it had multiple use cases. Given the time and resources we had, we decided that the interactive affirmations mirror was more feasible.

## Plan

In order to understand how to create the mirror and ensure that we built the final product by the deadline, we created a plan which states our timeline, how we plan to build the mirror, the materials needed, and a fall-back plan.

**1. Roles for Each Team Member**

- Pallavi Khanna - Hardware (building the mirror), helping out with storyboarding and UI and animations
- Pallavi Srinivas - storyboarding/UI design, visuals/animations using p5.js (generative art pieces as animations on interactive mirror), hardware
- Alina Patel - experience design, visuals/animations, hardware support
- Abiola Bolaji - hardware and physical engineering

**2. The Big Idea**

A smart mirror that has two modes: confident and calm.

Interface: water lilies floating by the bottom of the mirror (tabletop arch mirror) that either begin to bloom (open) as the user moves through the interaction, or closes. There would be an LED outline on the outside of the mirror that gradually glows brighter or darker/into a different color depending on the mode.

**3. The Project Timeline**

| Milestone | Date |
| :--- | :--- |
| Experience design / visuals | November 30 |
| Hardware | December 5 |
| Iterative testing | December 5–10 |
| Final presentation | December 7 |
| Documentation | December 14 |

**4. Hardware & Materials**

*Mirror and display*
- 18 × 24-inch two-way mirror acrylic
- HDMI monitor (we used an ASUS monitor, stood on its side behind the mirror)
- Micro-HDMI-to-HDMI cable to connect the Raspberry Pi 5 to the monitor

*Electronics and interaction*
- Raspberry Pi 5
- MicroSD card, 32 GB or larger
- USB-C power supply for the Pi
- 5 V addressable RGB LED strip. We planned about 2.5 m at 30 LEDs/m and ended up using a full 5 m reel at 60 LEDs/m (300 LEDs).
- 5 V 5 A power supply for the LED strip
- USB webcam with a built-in microphone (gestures and voice)
- 2 push buttons (backup input)

*Frame*
- Plywood, screws, and a metal bracket to hold the monitor

**5. Fallback Plan**

Interactive coffee table with a concrete musical interaction (streaming/music reactive LEDs/music visualizer)

## Design Process 

#### 1. Storyboarding

We created interaction storyboards to map out the user experience for each of the mirror's three modes. These helped us visualize how users would select a mode through hand gestures, interact with the on-screen instructions, and receive feedback through the animations and LED lights.

<p align="center">
  <img width="600" alt="Screenshot 2026-12-14 at 3 57 31 PM" src="https://github.com/user-attachments/assets/1f2b85cd-5e20-44ae-94c3-3340483d9d4e" />
</p>

<p align="center">
  <img width="600" alt="Screenshot 2026-12-14 at 4 01 49 PM" src="https://github.com/user-attachments/assets/218c0b41-5804-4322-9a30-684a1b9dd8ba" />
</p>

<p align="center">
  <img width="600" alt="Screenshot 2026-12-14 at 4 02 05 PM" src="https://github.com/user-attachments/assets/190daf14-f5e2-4cc4-96e5-facf0c5a2f25" />
</p>

#### 2. Creating the Visuals

We agreed upon the visuals after discussing and hashing out the storyboard and knew that we were going for calming visuals that supported the feeling of guided meditation and self-help. Instead of creating key-frame animations for every possible state, we recognized that utilizing generative art would be the best way to develop interactive animation visuals that responded to a variety of different types of input.

As a team, we decided to utilize p5.js, a web-based generative art platform that enables us to make designs that are responsive to various different types of input. We leveraged Claude Code to help generate code to make our visualizations. The initial component we designed were the lotus visuals, as we wanted them to open and close when prompted. The lighting and colors used to depict the lotuses during different times of day and modes smoothly changed as the user went between modes. While the lotus visualization was perfected, the visualizations didn’t yet include the different modes that we aimed to include, notably Confident, Calm, Stretch.

<p align="center">
  <img width="600" alt="Screenshot 2026-12-14 at 4 09 40 PM" src="https://github.com/user-attachments/assets/228ecdcd-e508-4bbc-bfaf-cd0751e0ff44" />
</p>

We added modes for Confident and Calm to induce the user to repeat positive affirmations and practice mindful breathing. In the Confident mode, the mic on the device picks up on the audio the user is saying and checks if it matches the affirmation on the screen, only then does the next affirmation appear.

Upon testing on the Pi and playing the visualizer on the monitor, we realized that we needed to rotate the visualization by 90 degrees to fill the entire screen; we tried altering the setting, but we found this method to be the easiest and most intuitive. We also tested by putting the mirror in front of it to get a feel for what the overall device looked and felt like from a user's perspective.

<p align="center">
  <img width="600" alt="Screenshot 2026-12-14 at 4 13 04 PM" src="https://github.com/user-attachments/assets/274bbbd0-dee9-4ec4-8937-09dcf9944063" />
</p>

We noticed that although the visualizations looked nice on a normal computer screen and the monitor, it was far too dull to easily be seen through the two-way mirror. To improve this, we enhanced the colors in the visualization to make them even brighter and vibrant, as this will inevitably become duller once we construct the frame and add our two way mirror again.

<p align="center">
  <img width="600" alt="Screenshot 2026-12-14 at 4 30 46 PM" src="https://github.com/user-attachments/assets/fb820938-2cf9-46e7-9607-e6fe2e93373c" />
</p>

**Visualizer:** <https://editor.p5js.org/pallvisrinivas/sketches/MJa5ypkMr>

#### 3. Making the Pi interactive

A p5 sketch in a browser can't read a camera gesture, use GPIO buttons, drive an LED strip, or recognize speech offline. The browser's speech API needs Google's cloud service and doesn't work inside the Pi's kiosk browser. To connect the sketch to the hardware, we run it inside [MagicMirror² v2.38](https://github.com/MagicMirrorOrg/MagicMirror) with a custom module, [`MMM-LilyMirror`](https://github.com/9JAyemi/Interactive-Lab-Hub/tree/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror), that links it to the Pi's sensors and lights.

#### The interaction flow

```
           thumbs up                         fist / thumbs up / open palm
  IDLE  ─────────────►  MENU  ─────────────────────────────────────────►  CONFIDENT / CALM / STRETCH
  affirmation every     "How do you want to feel?"                        │
  15 s, LEDs cycle      back to IDLE after 60 s with no input            │ thumbs down
     ▲                     ▲                                              │
     │                     └──────────────────────────────────────────────┘
     └──────────── "Carry this with you today" / "Well done" ────────────┘
```

| Mode | Gesture | What happens |
| :--- | :--- | :--- |
| **Confident** | ✊ Fist | Five affirmations ("I am loved", "I am successful", "I am intelligent", "I am capable", "I am strong") appear one at a time. When the mirror hears the last word, the LEDs blink, the lilies open a little more, and the lights move from pink to gold. It ends with "Carry this with you today". |
| **Calm** | 👍 Thumbs up | Five rounds of breathing (inhale 4 s, hold 4 s, exhale 5 s) with a circle that grows and shrinks. The scene switches to night, the lilies close a little after each round, and the periwinkle lights dim. Soft music fades in. |
| **Stretch** | ✋ Open palm | Four stretches (neck left, neck right, overhead reach, chest opener). Each has 5 s to get into position and a 30 s hold with a countdown ring, while the LEDs fill up both sides of the frame. |

A 👎 thumbs down leaves any mode and returns to the menu.

| Input | Detected by | Meaning |
| :--- | :--- | :--- |
| 👍 Thumbs up | Camera (MediaPipe hands) | Button **A**: wake, choose Calm, next |
| 👎 Thumbs down | Camera | Button **B**: back / exit |
| ✋ Open palm | Camera | Button **C**: choose Stretch |
| ✊ Fist | Camera | Button **D**: choose Confident |
| Saying the affirmation | Webcam microphone (offline speech) | Moves to the next affirmation in Confident |
| Push buttons | GPIO17 / GPIO27 | Buttons A / B (backup) |
| Keyboard `A` `B` `C` `D` | Keyboard | Testing without hardware |

#### System architecture

```
 INPUT                         COMPUTATION (Raspberry Pi 5)                              OUTPUT
 ─────                         ───────────────────────────                               ──────
                       ┌───────────────────── MagicMirror² (Electron) ─────────────────────┐
                       │                                                                    │
                       │  MMM-LilyMirror.js (browser side)                                  │
                       │    └─ iframe: sketch/index.html                                    │
                       │         ├─ mirror-bridge.js  (stands in for the Web Speech API)    │   HDMI ──► monitor behind
                       │         └─ sketch.js         (p5.js lilies, flow, getLedState())   │──────────► two-way acrylic
                       │                    ▲ pressA/B/C/D()        │ LED colour (every 50 ms)
                       │                    │ transcripts           ▼                        │
                       │  node_helper.js (Node side): starts the 3 Python helpers and       │
                       │  passes JSON lines between them and the sketch                     │
                       └─────────▲────────────────────▲──────────────────────┬─────────────┘
                                 │                    │                      │
 USB webcam ──► gesture_listener.py         voice_listener.py ◄── webcam mic │ {"cmd":"led",...}
                (MediaPipe hands,           (sherpa-onnx streaming            ▼
                 Lab 5 venv)                 Zipformer, Lab 3 venv)    mirror_hw.py ──► GPIO2 ──► WS2812 LED strip
                                                                       (gpiozero + Pi 5     (300 LEDs, 5 V 5 A supply)
 Push buttons ──► GPIO17 / GPIO27 ──────────────────────────────────►   NeoPixel driver)
                                                                       screen_brightness.py ──► monitor brightness (DDC/CI)
```

**Messages (JSON lines over stdin/stdout)**

| From → To | Message |
| :--- | :--- |
| Python → mirror | `{"type":"button","button":"A"}` |
| Python → mirror | `{"type":"transcript","text":"I am loved"}` |
| Python → mirror | `{"type":"status","message":"..."}` |
| Mirror → `mirror_hw.py` | `{"cmd":"led","color":[255,50,150],"brightness":0.8,"fill":0.4,"from":"both"}` |
| Mirror → `voice_listener.py` | `{"cmd":"listen","on":true}` (the mic only listens while an affirmation is on screen) |

**Where computation happens, and why.** Everything runs on the Pi. The sketch decides *what counts*: for example, the list of accepted words for each affirmation is in `sketch.js`. The Python helpers only report what they see and hear. This kept the visuals and the hardware separate, so the team could keep changing the experience in the p5 web editor and pull it onto the Pi with one script (`update-sketch.sh`) without touching the hardware code. The visualizer stays as it is in the p5 editor: `mirror-bridge.js` loads before it and puts the Pi's offline speech recognizer in place of the browser's.

#### Code

All of the code is in [`MagicMirror/`](https://github.com/9JAyemi/Interactive-Lab-Hub/tree/Fall2026/FinalProject/MagicMirror).

| File | What it does |
| :--- | :--- |
| [`config/config.js`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/config/config.js) | Loads MMM-LilyMirror full screen and sets the pins, LED count, brightness, microphone, and Python environments |
| [`MMM-LilyMirror.js`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/MMM-LilyMirror.js) | Shows the sketch in a full-screen iframe, sends buttons, gestures, and transcripts to it, and reads `getLedState()` every 50 ms |
| [`node_helper.js`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/node_helper.js) | Starts the Python helpers, passes JSON lines back and forth, restarts a helper if it crashes (up to 5 times), and sets the monitor brightness at start-up |
| [`sketch/sketch.js`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/sketch/sketch.js) | The p5.js visualizer: water, lilies, text, the Idle → Menu → Confident/Calm/Stretch flow, LED colours, and music. Every setting is in `CONFIG` at the top |
| [`sketch/mirror-bridge.js`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/sketch/mirror-bridge.js) | Stands in for the browser's `SpeechRecognition` (which needs Google's cloud and doesn't work in Electron) and passes on transcripts from the Pi's offline recognizer, so `sketch.js` runs unchanged |
| [`hardware/gesture_listener.py`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/gesture_listener.py) | Turns MediaPipe hand landmarks into thumbs up / down / open palm / fist. A gesture has to be held for 0.5 s, followed by a 1.5 s cooldown |
| [`hardware/voice_listener.py`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/voice_listener.py) | Offline speech. Default: a sherpa-onnx streaming Zipformer that reacts about 0.3 s after the last word. Alternative: Silero VAD + faster-whisper `tiny.en` (about 1.4 s) |
| [`hardware/mirror_hw.py`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/mirror_hw.py)| GPIO buttons (gpiozero) and the LED strip (Pi 5 NeoPixel driver, or `pi5neo` over SPI) |
| [`hardware/screen_brightness.py`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/screen_brightness.py) | Turns the monitor's own brightness up to the maximum over HDMI (DDC/CI), so the picture shows through the acrylic |
| [`hardware/led_test.py`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/led_test.py), [`led_count.py`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/led_count.py)| Test the LED strip and count its LEDs |
| [`hardware/get_models.sh`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware/get_models.sh) | Downloads the streaming speech model (not stored in git) |
| [`update-sketch.sh`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/modules/MMM-LilyMirror/update-sketch.sh) | Pulls the latest `sketch.js` from the team's p5 web editor sketch |

**Gesture detection.** MediaPipe returns 21 landmarks for each hand.
- *Thumbs up/down:* the four fingers must be curled (each fingertip closer to the wrist than its middle joint), and the thumb must be stretched out and point mostly straight up or down, past every other landmark.
- *Open palm:* all four fingers are straight and pointing up, with the thumb out to the side.
- *Fist:* every finger is curled and the thumb is tucked against them.

```python
# hardware/gesture_listener.py
vertical = dy / (math.hypot(dx, dy) + 1e-6)          # thumb direction, -1 = straight up
if vertical < -0.7 and lm[tip][1] < min(others) - margin:
    return "up"
if vertical > 0.7 and lm[tip][1] > max(others) + margin:
    return "down"
```

**Voice.** The microphone only listens while an affirmation is on screen. Partial transcripts are sent while the person is still speaking, and the sketch checks them against that affirmation's `accept` list. For "I am loved", hearing `loved`, `love`, or `loves` counts.

```js
// sketch/sketch.js
{ text: 'I am loved',       accept: ['loved', 'love', 'loves'] },
{ text: 'I am successful',  accept: ['successful', 'success', 'successfully'] },
```

**LEDs.** The sketch's `getLedState()` returns a colour, a brightness, and, during countdowns, a `fill` value (how much of the strip is lit). MMM-LilyMirror reads it every 50 ms and sends it to `mirror_hw.py` only when it changes.

| State | LED behaviour |
| :--- | :--- |
| Idle / menu | Slow fade through blue → white → pink → purple |
| Confident | Pink, moving to gold as affirmations are completed. Blinks 3 times after each one |
| Calm | Periwinkle, dimming after each breathing round. The strip fills up both sides of the frame during each phase |
| Stretch | Soft periwinkle that brightens as you go. The strip fills up during each 30 s hold |

#### Wiring

| From | To |
| :--- | :--- |
| Button A | GPIO17 (physical pin 11) and GND |
| Button B | GPIO27 (physical pin 13) and GND |
| LED strip DIN | GPIO2 (physical pin 3) |
| LED strip 5 V / GND | 5 V 5 A supply |
| Supply GND | Pi GND (shared ground) |
| Monitor | Pi micro-HDMI |
| Webcam (camera + mic) | Pi USB |

LED brightness is capped at `0.175` in `config.js`. A full 300-LED strip at full white would draw far more than the 5 A supply can give. About 0.35 is the safe maximum for that supply, and we use half of it.

#### 4. Creating the Mirror Frame

As we were unable to find a frame without a glass pane that would hold the monitor as well as the mirror adequately, we decided to build the frame of the mirror. Our first step was to identify the different pieces we needed. To do that, we made a blueprint of how we wanted the frame to look like along with the dimensions of different pieces we needed.

<p align="center">
  <img width="600" alt="Screenshot" src="https://github.com/user-attachments/assets/8cbe1e16-1a06-487f-a385-5a848f75cbd4" />
</p>

This image demonstrated how we wanted the mirror to be built. Our goal was to make the mirror resemble a vanity mirror and also be able to hide the monitor. In order to build the frame, we decided to use plywood and screws to hold different parts of the frame together.

<p align="center">
  <img width="600" alt="Screenshot" src="https://github.com/user-attachments/assets/bd570db9-899d-4744-9195-4fd04c1be6de" />
</p>

To create the frame, we measured the monitor and the mirror which helped us determine the different pieces of wood we needed as shown above in the picture. This included pieces to create the edges of the mirror, hide the monitor, and hold the monitor in place.

For the edges of the mirror, we cut the plywood into four skinny trapezoids so they would fit and not overlap when we assembled the frame. The dimensions were:

- 20 x 2 inches for the height
- 26 x 2 inches for the width

To build the part that would hide the monitor, we cut the wood into four rectangles that had dimensions of:

- 19 x 2.5 inches for the height
- 24 x 2.5 inches for the width

Lastly, we cut three pieces of plywood to help hold the monitor in place behind the mirror. Their dimensions were 19 x 1 inches.

Once we cut all these pieces of wood we started to put the frame together.

<p align="center">
  <img width="400" alt="IMG_1127" src="https://github.com/user-attachments/assets/fec7644f-071d-494d-a21a-33a55788213f" />
</p>

<p align="center">
  <img width="400" alt="IMG_8160" src="https://github.com/user-attachments/assets/0a963a9d-0e49-4796-a577-21cb482e7f9c" />
</p>

Since the three pieces we cut to hold the monitor ended up being too long, we found a metal piece which allowed us to attach the monitor to one of the three pieces which we attached to the frame.

<p align="center">
  <img width="600" alt="Screenshot 2026-12-13 at 8 38 18 PM" src="https://github.com/user-attachments/assets/d781d251-befc-4143-b861-2919b0c8f699" />
</p>

Once we built the frame, this is what the mirror looked like.

<p align="center">
  <img width="400" alt="IMG_4069" src="https://github.com/user-attachments/assets/484b5d5e-8eb3-4e24-940f-46d13ffefbc4" />
</p>

As a final touch, we also added LEDs. As stated above, the LEDs helped communicate to the user that the system received the user’s input. It also provided additional cues such as a progress bar for the stretching and guided breathing countdown.

<p align="center">
  <img width="400" alt="IMG_4090" src="https://github.com/user-attachments/assets/39f64b71-92d2-4fb3-b8cf-dbe55e0e0d3e" />
</p>

## The Final Product

After putting everything together including the pi and visualizer, this was what the final product looked like.

<p align="center">
  <img width="400" alt="IMG_4093" src="https://github.com/user-attachments/assets/2a3d10ae-2439-4e2e-a02d-d48d46b64ef2" />
</p>

## How to Rebuild and Run It

Tested on a Raspberry Pi 5 running Raspberry Pi OS (Bookworm, Wayland).

**1. MagicMirror**

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror
npm install            # node_modules is not in git
```

**2. Python environments.** The mirror uses three virtual environments. Two of them are the ones from earlier labs:

```bash
# LED strip + buttons
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware
python3 -m venv .venv
.venv/bin/pip install gpiozero lgpio Adafruit-Blinka adafruit-circuitpython-neopixel Adafruit-Blinka-Raspberry-Pi5-Neopixel

# voice: Lab 3 venv (faster-whisper, sounddevice) + sherpa-onnx, and the streaming model
"$HOME/Interactive-Lab-Hub/Lab 3/.venv/bin/pip" install sherpa-onnx
./get_models.sh

# gestures: Lab 5 venv (mediapipe, opencv), nothing extra needed
```

The paths to these environments are set in [`config/config.js`](https://github.com/9JAyemi/Interactive-Lab-Hub/blob/Fall2026/FinalProject/MagicMirror/config/config.js) (`python`, `voicePython`, `gesturePython`).

**3. Test each part on its own** (stop the mirror first):

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror/modules/MMM-LilyMirror/hardware
.venv/bin/python led_test.py                                                # pink, gold, periwinkle, running dot
.venv/bin/python mirror_hw.py --button-a 17 --button-b 27 --led-pin D2 --led-count 300   # press the buttons
"$HOME/Interactive-Lab-Hub/Lab 5/.venv/bin/python" gesture_listener.py --debug    # show a thumbs up
"$HOME/Interactive-Lab-Hub/Lab 3/.venv/bin/python" voice_listener.py --mic "Usb Audio Device" --debug   # say "I am loved"
python3 screen_brightness.py --get
```

**4. Start the mirror**

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror
npm start
```

**Developer keys** (on the mirror): `A` `B` `C` `D` = buttons, `H` = status line, `L` = preview the LED outline on screen, `F` = fullscreen, `R` = rotate.

**Changing the visuals.** The visualizer is developed in the p5 web editor. To pull the latest version onto the Pi (the current `sketch.js` is kept as `sketch.js.bak`):

```bash
cd ~/Interactive-Lab-Hub/FinalProject/MagicMirror/modules/MMM-LilyMirror
./update-sketch.sh
```

---

## Iteration

| Version | What changed | Why |
| :--- | :--- | :--- |
| v1: p5 editor | Lotus visuals with day and night looks, then the Confident / Calm flow, using the browser's speech API and keyboard A/B | A quick prototype of the experience |
| v2: brighter visuals | More saturated, brighter colours; visualizer rotated 90° | The first test behind the two-way mirror was far too dull, and the monitor is stood on its side |
| v3: on the Pi | MagicMirror module, GPIO buttons, LED strip following `getLedState()`, offline voice with faster-whisper | The browser speech API doesn't work inside MagicMirror's Electron, and the mirror should work without internet |
| v4: gestures | Camera thumbs up / down replaced the buttons as the main input, matching the storyboards | Reaching for buttons on the side of a mirror felt awkward, and a touch-free mirror fits a bathroom or vanity |
| v5: faster voice | Streaming Zipformer instead of whisper | Waiting about 1.4 s after each affirmation broke the rhythm. Streaming reacts about 0.3 s after the last word |
| v6: Stretch and polish | Stretch mode, open palm / fist gestures, music, countdown fill on the LEDs, full 5 m LED strip, monitor brightness set over HDMI, the custom plywood frame | The main feedback that we received from our functional checkoff was to incorporate more gestures rather than just a thumbs up or thumbs down  |

---

## User Testing 

After we assembled the pieces together, we tested our product with a couple of users. The links below are videos of different users testing the product.

[User #1](https://drive.google.com/file/d/12p6MaCDoSMPUrOXalfSlAalGPS0umxdn/view?usp=sharing)

[User #2](https://drive.google.com/file/d/1AYczA7OdLwkQrV-idi44fJ9jzlgZ5I7E/view?usp=sharing)

[User #3](https://drive.google.com/drive/u/1/folders/1SEagicwPIRUX_nD0GHPg3xZEtwYYLoWU)

In order to test our final device we presented it to the class on December 7th and had a few classmates try it as shown in the videos above. Additionally, we had the opportunity to present this final prototype in the MakerLAB showcase where potential students, students from other classes, and professors were able to test it. 

**What we asked them to do, and what we told them beforehand**

Prior to users trying the smart mirror, we explained to them briefly that this was a smart mirror that allowed users to relax and gain confidence through affirmations, guided breathing, and stretches. Additionally, in order to see how well our product works, we asked them to try a mode of their choosing - some tried all of them giving us a better idea of what to improve. Initially, we let them try it to see if they could understand how to activate each mode. However, if they got stuck and did not understand how interact with the mirror we guided them through the interaction.

**What did they expect before trying?**

We received mixed reactions about user's initial reactions prior to trying the mirror. Some did not understand what it was or how to start interacting with it, while others were able to understand quickly that this was a smart mirror. When trying to activate it, some assumed that it was a touch screen. Additionally, many individuals expressed that this reminded them of a fitness mirror.

**What surprised them? Where did they get stuck? (e.g. which gestures were hard to make, which words were misheard)**

The interactions of users making gestures as well as reciting the affirmations were both an element of surprise as well as instances where they would get stuck on. For instances, when users played around with reciting the affirmations, they were surprised to see that the mirror understood what they were saying to move on to the next affirmation. However, an instance users commonly got stuck on were the gestures. Especially the gestures to go back to the main menu that displayed the three modes. When running our product with users, we discovered that the stretching exercises can become lengthy, so we added an extra gesture so users can go back to the main menu if they did not want to continue. However, the camera did not do well in detecting these instances and often would stay in the stretching mode. A common cause for these issues were that the display was hard to see so individuals struggled to read and understand the gestures they had to do. 

**What would they change?**

In order to fix these issues, many users suggested to have the camera embedded at different parts of the mirror frame so that individuals with different heights can successfully interact with the product. This also may allow the system to detect and respond to the gestures better. As we were able to find a dim light room when we were presenting the product to our class, but were not able to find a darker area in the MakerLAB, some users had a harder time interacting with the product and suggested to maybe improve the brightness.

**What we changed because of it?**

As our presentation day and the MakerLAB, were on the last day and day after the course ended we were not able to make substantial changes. However, when were initially testing our mirror for the functional check-off we did notice that the display was difficult to see. For this reason, we tried to make edits in the p5.js visualizer and planned to present our product in a darker corner for the final presentation. However, this is problem that still persists and plan to improve upon if we have a chance to build a full-scale Smart Affirmations Mirror in the future.

## Reflections & Future Directions 

Although we have a couple of technical and UI errors to fix, many users did express that this was something that they would use and it would be nice to see the full product built as this could help them when their stress, start their mornings, and stretch when they're sitting on the computer all day. Somethings that worked well was the confident mode as well as the calm mode as most users were able to understand what was happening and also complete both modes. One thing that I believe helped with this was the feedback that the LEDs gave to the users. As soon as the device heard the user recite the affirmation, it flashed. Users asked minimal questions during this period.

One area that was harder than we thought was creating the physical build of the mirror and the frame. This is because initially we thought that it would not be difficult in making a frame as we could use a photo frame or jersey frame for inspiration. However, since this had a different use case, this required more customizations. As a result, we nearly spent one whole day just to build the frame.

Something we learned and wish we knew at the start was how expensive and complex building physical products can be. Initially, when creating the concept, we brainstormed many ideas on how the user can interact with the product. One of which was having the mirror being a touch screen, as we thought it would be an intuitive option as most individuals have a smartphone already. However, the monitor and material to make the mirror a touchscreen, was more than $100 itself. Additionally, the technical component was also complex since we had to brainstorm interactions for almost every aspect of the mirror. This also involved combining different concepts we learned throughout the semester and see how they fit together without making the other interaction inoperable. This technical component along with the physical build of the mirror really showed us how complex building physical digital products can get.

If we had the chance to build the full product, somethings we would incorporate, in addition to fixing the issues, is maybe having an avatar or an illustration that demonstrates each stretch as some testers took a minute to understand each one. As the stretches are the same each round, I would also add a bank of stretches so the user does not get tired doing the same ones again and again. Lastly, I would improve the physical build of the mirror, so it hides the extra wires, monitor, and pi in a much cleaner manner.

## Group Work Distribution

| Team member | Planned role | Contributions |
| :--- | :--- | :--- |
| Pallavi Khanna | Hardware (building the mirror), storyboarding, UI and animations | Researched and gathered the materials needed for the physical build, worked with the MakerLAB manager to build the frame and put the mirror together |
| Pallavi Srinivas | Storyboarding/UI design, p5.js visuals and animations, hardware | Created the user interface for the mirror through p5.js, provided support for the physical build |
| Alina Patel | Experience design, visuals/animations, hardware support | Created the concept of the mirror and what each mode should do, provided support for the physical build |
| Abiola Bolaji | Hardware and physical engineering | Programmed the Pi and implemented the interactions so users can actually test out the product |

## Personal Reflection

For me this project reminded me of how powerful a raspberry pi can be for personal electronics and how many applications it can be used for. I enjoyed this project a lot for the fact that I got to use my background in ECE for the circuitary as well as programming skills for the pi interface. One thing I wish I worked more indepthly on was the human interaction however. It would have been nice to incorporate some features such as being able to pause the timer for certain timed interactions or use the camera for more motion senesing applications but a lot of this feedback came from our demos. Overall though, the process, planning, and execution worked well and I enjoyed this project a lot.

#### Other Resources 

[Instructions on How to Create the Mirror](https://www.instructables.com/How-to-Build-a-Raspberry-Pi-Smart-Mirror/) 

Claude to create the code for the p5.js visualizer
