# Pi5 ArUco Laser Control

A Raspberry Pi 5 project that uses computer vision to detect ArUco markers and control a laser module. When the camera detects the marker, the laser turns on. When the marker leaves the frame, the laser turns off.

## ⚠️ Safety Warning

This project uses a **Class 3B 100mW 850nm infrared laser**. This is invisible to the naked eye and can cause permanent eye damage.

- Always wear appropriate laser safety goggles (OD 3+ for 800-900nm)
- Never point the laser at people, animals, or reflective surfaces
- Use in a controlled environment with appropriate warnings
- Ensure proper laser safety training before operation

## Hardware Requirements

- Raspberry Pi 5
- IMX219 NoIR Camera Module (connected to CAM0)
- [Edmund Optics 100mW 850nm Alignment Laser Diode](https://www.edmundoptics.com/p/100mw-850nm-alignment-laser-diode/46636/) (or similar TTL-controlled laser)
- 10K ohm resistor (for pull-down)
- Jumper wires

## Wiring

| Laser Wire | Pi 5 Connection |
|------------|-----------------|
| DC5V+ | Pin 2 or 4 (5V) |
| GND | Any GND pin |
| TTL+ | GPIO22 (Pin 15) |
| TTL- | Any GND pin |

**Important:** Add a 10K pull-down resistor between GPIO22 and GND to prevent the laser from turning on during boot.
```
GPIO22 ----+---- TTL+
           |
          10K
           |
GND -------+---- TTL-
```

> **Note:** This laser module uses inverted TTL logic (LOW = on, HIGH = off). The code accounts for this.

## Software Requirements

- Raspberry Pi OS (Bookworm or later)
- Python 3
- OpenCV with ArUco support
- picamera2
- lgpio

## Installation

1. Clone this repository:
```bash
   git clone https://github.com/davidvs-rwl/pi5-laser-control.git
   cd pi5-laser-control
```

2. Install dependencies:
```bash
   sudo apt update
   sudo apt install -y python3-opencv python3-picamera2 python3-lgpio
```

3. Print an ArUco marker:
   - Go to https://chev.me/arucogen/
   - Select dictionary: 4x4 (50)
   - Marker ID: 0
   - Size: 150mm
   - Download and print

## Usage

Run the script:
```bash
python3 aruco_laser.py
```

- Point the camera at the printed ArUco marker
- The laser will turn on when the marker is detected
- The laser will turn off when the marker is removed from view
- Press `q` to quit (if running with display) or `Ctrl+C` (if running headless)

## Configuration

To use a different GPIO pin, edit `LASER_PIN` at the top of `aruco_laser.py`:
```python
LASER_PIN = 22  # Change to your GPIO pin
```

To detect a different marker ID, modify the detection condition:
```python
if ids is not None and 0 in ids:  # Change 0 to your marker ID
```

## License

MIT License - See [LICENSE](LICENSE) for details.

## Contributing

Pull requests welcome. For major changes, please open an issue first.
