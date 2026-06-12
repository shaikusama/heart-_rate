from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class GraphPlot:

    def __init__(self, root):

        self.freq_data = []
        self.hr_data = []

        self.fig = Figure(figsize=(8, 4), dpi=100)

        self.ax1 = self.fig.add_subplot(211)
        self.ax2 = self.fig.add_subplot(212)

        self.ax1.set_title("Eye Frequency (Hz)")
        self.ax2.set_title("Heart Rate (BPM)")

        self.ax1.set_ylabel("Hz")
        self.ax2.set_ylabel("BPM")

        self.ax1.grid(True)
        self.ax2.grid(True)

        self.canvas = FigureCanvasTkAgg(
            self.fig,
            master=root
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=False
        )

    def update(self, freq, bpm):

        self.freq_data.append(freq)
        self.hr_data.append(bpm)

        if len(self.freq_data) > 100:
            self.freq_data.pop(0)

        if len(self.hr_data) > 100:
            self.hr_data.pop(0)

        self.ax1.cla()
        self.ax2.cla()

        self.ax1.plot(
            self.freq_data,
            linewidth=2
        )

        self.ax2.plot(
            self.hr_data,
            linewidth=2
        )

        self.ax1.set_title(
            f"Eye Frequency : {freq:.2f} Hz"
        )

        self.ax2.set_title(
            f"Heart Rate : {bpm:.1f} BPM"
        )

        self.ax1.grid(True)
        self.ax2.grid(True)

        self.canvas.draw_idle()