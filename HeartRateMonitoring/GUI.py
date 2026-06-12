import tkinter as tk
from PIL import Image, ImageTk
import cv2

from webcam import Webcam
from face_detection import FaceDetector
from signal_processing import SignalProcessor
from heart_rate import HeartRateCalculator
from graph_plot import GraphPlot


class HeartRateApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Eye Frequency & Heart Rate Monitoring")
        self.root.geometry("1200x900")

        self.cam = Webcam()
        self.detector = FaceDetector()
        self.processor = SignalProcessor()
        self.hr = HeartRateCalculator()

        self.running = False

        # Graph Section
        self.graph = GraphPlot(root)

        # Information Section
        info_frame = tk.Frame(root)
        info_frame.pack(pady=10)

        self.freq_label = tk.Label(
            info_frame,
            text="Eye Frequency: 0.00 Hz",
            font=("Arial", 16, "bold")
        )
        self.freq_label.pack()

        self.bpm_label = tk.Label(
            info_frame,
            text="Heart Rate: 0 BPM",
            font=("Arial", 16, "bold")
        )
        self.bpm_label.pack()

        self.blink_label = tk.Label(
            info_frame,
            text="Blink Count/Minute: 0",
            font=("Arial", 16, "bold")
        )
        self.blink_label.pack()

        self.accuracy_label = tk.Label(
            info_frame,
            text="Accuracy: 0%",
            font=("Arial", 16, "bold")
        )
        self.accuracy_label.pack()

        # Webcam Section
        self.video_frame = tk.Frame(root)
        self.video_frame.pack(pady=10)

        self.video_label = tk.Label(self.video_frame)
        self.video_label.pack()

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        self.start_btn = tk.Button(
            button_frame,
            text="Start",
            width=15,
            command=self.start_camera
        )
        self.start_btn.pack(side=tk.LEFT, padx=10)

        self.stop_btn = tk.Button(
            button_frame,
            text="Stop",
            width=15,
            command=self.stop_camera
        )
        self.stop_btn.pack(side=tk.LEFT, padx=10)

    def start_camera(self):

        if not self.running:
            self.cam.start()
            self.running = True
            self.update_frame()

    def stop_camera(self):

        self.running = False
        self.cam.stop()

    def update_frame(self):

        if not self.running:
            return

        frame = self.cam.get_frame()

        if frame is not None:

            eyes = self.detector.detect_eyes(frame)

            freq = 0.0
            bpm = 0.0
            accuracy = 0
            blink_count = 0

            if len(eyes) > 0:

                x, y, w, h = eyes[0]

                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (255, 0, 0),
                    2
                )

                signal = self.processor.extract_signal(
                    frame,
                    (x, y, w, h)
                )

                freq, bpm, accuracy = self.hr.calculate(signal)

                blink_count = int(freq * 60)

                self.graph.update(freq, bpm)

            self.freq_label.config(
                text=f"Eye Frequency: {freq:.2f} Hz"
            )

            self.bpm_label.config(
                text=f"Heart Rate: {bpm:.1f} BPM"
            )

            self.blink_label.config(
                text=f"Blink Count/Minute: {blink_count}"
            )

            self.accuracy_label.config(
                text=f"Accuracy: {accuracy}%"
            )

            rgb = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            img = Image.fromarray(rgb)

            img = img.resize((700, 400))

            imgtk = ImageTk.PhotoImage(img)

            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)

        self.root.after(
            30,
            self.update_frame
        )


root = tk.Tk()

app = HeartRateApp(root)

root.mainloop()