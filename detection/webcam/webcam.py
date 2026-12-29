import cv2

class Webcam:

    def __init__(self, camera_id=0):
        self.camera = cv2.VideoCapture(camera_id)

    def start(self):

        if not self.camera.isOpened():
            print("Webcam not detected!")
            return

        print("SWIMPILOT Webcam Started!")

        while True:
            success, frame = self.camera.read()

            if not success:
                break

            cv2.imshow("SWIMPILOT AI", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.stop()

    def stop(self):
        self.camera.release()
        cv2.destroyAllWindows()
