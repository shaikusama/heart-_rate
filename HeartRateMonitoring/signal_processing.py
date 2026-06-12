import numpy as np

class SignalProcessor:

    def __init__(self):
        self.signal = []

    def extract_signal(self, frame, roi):

        x, y, w, h = roi

        region = frame[y:y+h, x:x+w]

        if region.size == 0:
            return self.signal

        green_mean = np.mean(region[:, :, 1])

        self.signal.append(green_mean)

        if len(self.signal) > 300:
            self.signal.pop(0)

        return self.signal