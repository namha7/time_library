import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

def load_offset(logfile, max_seconds=None):
    offsets_node2 = []
    with open(logfile, "r") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 2:
                continue
            offsets_node2.append(float(parts[1]) * 1000)  # Sekunden -> Millisekunden
    offsets_node2 = np.array(offsets_node2)
    if max_seconds is not None:
        offsets_node2 = offsets_node2[:max_seconds]
    return offsets_node2

parser = argparse.ArgumentParser(description="Uhrfehler mit Übersicht und Zoom plotten.")
parser.add_argument("--zoom-start", type=int, default=1000,
                    help="Beginn des Zooms in simulierten Sekunden (Standard: 1000).")
args = parser.parse_args()

here = Path(__file__).resolve().parent
offsets = load_offset(here / "offset.log")
if len(offsets) < 2:
    parser.error("offset.log enthält weniger als zwei gültige Messpunkte.")
if not 0 <= args.zoom_start < len(offsets) - 1:
    parser.error(f"--zoom-start muss zwischen 0 und {len(offsets) - 2} liegen.")
zeiten = np.arange(len(offsets))

plt.rcParams["font.size"] = 12
fig, ax = plt.subplots(figsize=(6, 4))

ax.plot(zeiten, offsets, label="ntpd", linewidth=1)
ax.axhline(0, color="red", linestyle="--", label="Referenz (0ms)")

ax.set_xlabel("Zeit (Sekunden)")
ax.set_ylabel("Tatsächlicher Client-Uhrfehler (ms)")
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)

ax.set_xlim(0, len(offsets) - 1)
fig.tight_layout()
fig.savefig(here / "client_offset.svg", bbox_inches="tight")
plt.close(fig)

# Nur den ausgewählten Zeitraum plotten, damit die anfänglichen +100 ms
# nicht die automatische Skalierung der y-Achse bestimmen.
start = args.zoom_start
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(zeiten[start:], offsets[start:] * 1000, label="ntpd", linewidth=1)
ax.axhline(0, color="red", linestyle="--", label="Referenz (0 µs)")
ax.set_xlim(start, len(offsets) - 1)
ax.set_xlabel("Simulationszeit (s)")
ax.set_ylabel("Tatsächlicher Client-Uhrfehler (µs)")
ax.set_title(f"NTP-Basistest: Zoom ab {start} s")
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
ax.margins(y=0.1)
fig.tight_layout()
fig.savefig(here / "client_offset_zoom.svg", bbox_inches="tight")
fig.savefig(here / "client_offset_zoom.png", dpi=200, bbox_inches="tight")
plt.close(fig)
print(f"Gespeichert: {here / 'client_offset.svg'}")
print(f"Gespeichert: {here / 'client_offset_zoom.svg'}")
print(f"Gespeichert: {here / 'client_offset_zoom.png'}")
