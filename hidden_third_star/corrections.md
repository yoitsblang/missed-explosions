# Corrections

The forecast in [forecast.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/forecast.csv) stays as it was. What I find wrong afterwards is written down here.

**28 December 2026, 01:11 ET (22 minutes after the first version): the clock of the TESS pictures.** The times in TESScut pictures are corrected to the middle of the Solar System for the **middle of the camera chip**, not for the star itself. For this star that is 12 to 36 seconds, depending on the month. I had missed it.

What it changes: single eclipse times move by up to 13 seconds against each other, less than the 17 seconds I had allowed for. The whole clock, the forecast too, may be about 20 seconds late in absolute time. Calculated again from the start:

| | First version | Corrected |
|---|---|---|
| Third star goes round once in | 13.73 ± 0.19 years | 13.70 ± 0.16 years |
| Swing | 15.3 ± 0.5 minutes | 15.2 ± 0.5 minutes |
| Weight | 0.58 ± 0.02 Suns | 0.58 ± 0.02 Suns |
| Without the old data: period | 12.0 ± 0.6 years | 12.0 ± 0.4 years |
| Forecast until the end of 2032 | | moves by 0.3 minutes at most (without the old data: 1.0) |

Corrected times: [eclipse_times_corrected.csv](https://raw.githubusercontent.com/yoitsblang/missed-explosions/main/hidden_third_star/eclipse_times_corrected.csv). Code: [code/tess2.py](code/tess2.py), [code/etvb.py](code/etvb.py).
