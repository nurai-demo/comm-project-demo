"""AM modulation and envelope detection - a small demo for the Communications course."""
import numpy as np
import matplotlib.pyplot as plt

FS = 100_000        # sampling rate (Hz)
FM = 500            # message frequency (Hz)
FC = 10_000         # carrier frequency (Hz)
MU = 0.6            # modulation index

t = np.arange(0, 0.01, 1 / FS)
message = np.cos(2 * np.pi * FM * t)
carrier = np.cos(2 * np.pi * FC * t)
am = (1 + MU * message) * carrier

# envelope detector: rectify, then a simple moving-average low-pass filter
rectified = np.abs(am)
window = int(FS / FC) * 2
envelope = np.convolve(rectified, np.ones(window) / window, mode="same")

fig, ax = plt.subplots(3, 1, figsize=(9, 6), sharex=True)
ax[0].plot(t * 1e3, message, color="#0E7C86"); ax[0].set_title("Message m(t)")
ax[1].plot(t * 1e3, am, color="#0F2747", lw=0.6); ax[1].set_title(f"AM signal (mu = {MU})")
ax[2].plot(t * 1e3, envelope, color="#E8A33D"); ax[2].set_title("Recovered envelope")
ax[2].set_xlabel("time (ms)")
fig.tight_layout()
fig.savefig("images/am_result.png", dpi=150)
print("saved images/am_result.png")
