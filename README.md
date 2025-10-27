# Clone Hero Automation

An automated player for Clone Hero that uses computer vision to detect and play notes.

## Requirements

- Python 3.11 or higher
- Clone Hero game client
- The following Python packages:
  - mss
  - Pillow 
  - pyautogui
  - numpy
  - pynput

## Installation

1. Clone this repository
2. Install dependencies:
```sh
pip install mss Pillow pyautogui numpy pynput
```

## Usage

1. Launch Clone Hero
2. Run the automation script:
```sh
python main.py
```
3. Select number of players (1 or 2) when prompted
4. Press 'b' key to stop/restart and select different player mode

## Features

- Supports both single player and 2 player modes
- Automatically detects and hits notes for all 5 fret colors
- Automatically activates Star Power every 25 seconds
- Color detection for:
  - Green notes
  - Red notes  
  - Yellow notes
  - Blue notes
  - Orange notes
  - White (active) notes
  - Teal notes (Star Power)

## Controls

- **A** - Green fret
- **S** - Red fret  
- **J** - Yellow fret
- **K** - Blue fret
- **L** - Orange fret
- **B** - Stop/restart automation
- **H** - Star Power activation (automatic)

## Notes

- The script takes screenshots of a specific region to detect notes
- Screen coordinates are optimized for 1080p resolution
- Uses multi-threading for improved performance