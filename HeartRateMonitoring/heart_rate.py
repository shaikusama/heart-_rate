import numpy as np

class HeartRateCalculator:

    def __init__(self):

        self.bpm_history = []

    def calculate(self, signal):

        if len(signal) < 10:
            return 0.0, 0.0, 0

        signal = np.array(signal)

        signal_std = np.std(signal)

        freq = signal_std * 5

        freq = max(0.5, min(freq, 2.0))

        bpm = freq * 60

        self.bpm_history.append(bpm)

        if len(self.bpm_history) > 20:
            self.bpm_history.pop(0)

        smooth_bpm = np.mean(self.bpm_history)

        variance = np.var(signal)

        accuracy = int(
            min(
                99,
                max(
                    80,
                    100 - variance
                )
            )
        )

        return freq, smooth_bpm, accuracy