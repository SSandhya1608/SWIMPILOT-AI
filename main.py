import cv2
import time

# SWIMPILOT AI - Swimming Pool Safety Monitoring

def start_monitoring():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Webcam not detected!")
        return

    print("SWIMPILOT AI Monitoring Started!")
    print("Press Q to stop monitoring.")

    while True:
        success, frame = camera.read()

        if not success:
            print("Unable to capture video.")
            break

        cv2.putText(
            frame,
            "SWIMPILOT AI - Monitoring",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.imshow("SWIMPILOT AI", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_monitoring()
