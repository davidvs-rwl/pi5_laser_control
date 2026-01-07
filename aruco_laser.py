import cv2
import lgpio
from picamera2 import Picamera2
import time

# GPIO setup
LASER_PIN = 22
h = lgpio.gpiochip_open(4)
lgpio.gpio_claim_output(h, LASER_PIN)
lgpio.gpio_write(h, LASER_PIN, 1)  # Start with laser off (inverted logic)

# Camera setup (CAM0 - NoIR)
picam2 = Picamera2(0)
config = picam2.create_preview_configuration(main={"size": (640, 480)})
picam2.configure(config)
picam2.start()
time.sleep(1)  # Let camera warm up

# ArUco setup (older API for OpenCV 4.6)
aruco_dict = cv2.aruco.Dictionary_get(cv2.aruco.DICT_4X4_50)
aruco_params = cv2.aruco.DetectorParameters_create()

print("Looking for ArUco marker ID 0... Press 'q' to quit")

try:
    while True:
        frame = picam2.capture_array()
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)  # Convert 4-channel to 3-channel
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        corners, ids, rejected = cv2.aruco.detectMarkers(gray, aruco_dict, parameters=aruco_params)
        
        # Draw detected markers on frame
        if ids is not None:
            cv2.aruco.drawDetectedMarkers(frame, corners, ids)
        
        if ids is not None and 0 in ids:
            cv2.putText(frame, "LASER ON", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            lgpio.gpio_write(h, LASER_PIN, 0)  # LOW = on
        else:
            cv2.putText(frame, "LASER OFF", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            lgpio.gpio_write(h, LASER_PIN, 1)  # HIGH = off
        
        cv2.imshow("ArUco Detector", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("\nShutting down...")

finally:
    lgpio.gpio_write(h, LASER_PIN, 1)  # OFF on exit
    lgpio.gpiochip_close(h)
    picam2.stop()
    cv2.destroyAllWindows()
