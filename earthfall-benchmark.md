# Earthfall benchmark: the whole trip, v98 against v99 (27 Dec)

Every world low over the ground, climbing out, round to the night side, jumps, the sun, the deep places. ms a frame on the test machine (no graphics chip, 390 x 844): only good for comparing. Old and new were run in turns, a few worlds at a time: the machine changes speed by 5 to 10% between runs, so runs made hours apart are not a fair comparison. Single stops still carry about 5 to 10% noise. Changed: share of pixels that differ by more than 12 of 255.

Earth's first five stops: the photo tiles loaded only in the new run, hence the different picture. With tiles in both, they differ by 0.001 to 0.003.

Run it: `BENCH=1 SEED=7 OUT=name python3 -u test/run.py tour`, then `python3 test/delta.py before after` (test/README.md).

Earlier: v94 to v95 24113 to 20782 ms, -13.8%.

| Stop | v98 | v99 | Change | Average difference | Changed |
|---|---|---|---|---|---|
| earth-ground | 631.2 | 608.9 | -3.5% | 4.656 | 15.926% |
| earth-low | 532.2 | 547.5 | +2.9% | 3.464 | 8.411% |
| earth-high | 428.9 | 421.8 | -1.6% | 4.609 | 19.810% |
| earth-edge | 346.2 | 327.3 | -5.5% | 2.020 | 11.685% |
| earth-space | 255.0 | 246.2 | -3.4% | 0.479 | 1.051% |
| earth-far | 161.8 | 159.0 | -1.7% | 0.003 | 0.009% |
| earth-night | 224.7 | 222.8 | -0.8% | 0.061 | 0.022% |
| moon-jump | 165.3 | 113.4 | -31.4% | 0.170 | 0.128% |
| moon-ground | 378.5 | 329.6 | -12.9% | 0.104 | 0.109% |
| moon-low | 258.9 | 224.7 | -13.2% | 0.050 | 0.060% |
| moon-high | 133.8 | 118.5 | -11.4% | 0.048 | 0.066% |
| moon-edge | 130.3 | 101.9 | -21.8% | 0.040 | 0.054% |
| moon-space | 103.5 | 93.9 | -9.3% | 0.047 | 0.034% |
| moon-far | 106.7 | 81.1 | -24.0% | 0.068 | 0.132% |
| moon-night | 119.6 | 115.8 | -3.1% | 0.132 | 0.237% |
| mercury-ground | 319.9 | 352.4 | +10.1% | 0.118 | 0.131% |
| mercury-low | 229.2 | 219.7 | -4.1% | 0.080 | 0.110% |
| mercury-high | 143.1 | 156.3 | +9.2% | 0.044 | 0.053% |
| mercury-edge | 113.6 | 103.1 | -9.2% | 0.040 | 0.038% |
| mercury-space | 106.7 | 93.4 | -12.5% | 0.057 | 0.020% |
| mercury-far | 94.6 | 89.4 | -5.5% | 0.048 | 0.101% |
| mercury-night | 114.3 | 116.2 | +1.7% | 0.114 | 0.235% |
| venus-ground | 496.4 | 409.4 | -17.5% | 0.002 | 0.006% |
| venus-low | 342.5 | 316.2 | -7.7% | 0.001 | 0.005% |
| venus-high | 298.6 | 254.0 | -15.0% | 0.001 | 0.004% |
| venus-edge | 210.4 | 177.7 | -15.5% | 0.002 | 0.005% |
| venus-space | 190.0 | 169.7 | -10.7% | 0.002 | 0.007% |
| venus-far | 139.1 | 125.9 | -9.5% | 0.003 | 0.008% |
| venus-night | 187.5 | 147.7 | -21.2% | 0.004 | 0.014% |
| mars-ground | 345.0 | 317.9 | -7.8% | 0.012 | 0.014% |
| mars-low | 257.4 | 233.1 | -9.4% | 0.028 | 0.010% |
| mars-high | 260.4 | 232.4 | -10.8% | 0.008 | 0.023% |
| mars-edge | 188.5 | 151.4 | -19.7% | 0.006 | 0.011% |
| mars-space | 156.5 | 132.9 | -15.1% | 0.001 | 0.002% |
| mars-far | 108.8 | 101.0 | -7.2% | 0.001 | 0.000% |
| mars-night | 168.8 | 138.1 | -18.2% | 0.004 | 0.017% |
| ceres-ground | 192.0 | 166.4 | -13.3% | 0.001 | 0.002% |
| ceres-low | 156.7 | 132.5 | -15.4% | 0.002 | 0.002% |
| ceres-high | 120.8 | 100.4 | -16.8% | 0.001 | 0.002% |
| ceres-edge | 123.5 | 101.0 | -18.2% | 0.001 | 0.000% |
| ceres-space | 159.1 | 130.1 | -18.2% | 0.001 | 0.000% |
| ceres-far | 184.5 | 160.5 | -13.0% | 0.003 | 0.010% |
| ceres-night | 119.7 | 100.1 | -16.3% | 0.009 | 0.029% |
| comet-ground | 444.7 | 337.3 | -24.1% | 0.512 | 0.483% |
| comet-low | 429.6 | 324.5 | -24.5% | 0.548 | 0.497% |
| comet-high | 527.8 | 358.4 | -32.1% | 0.714 | 0.749% |
| comet-edge | 479.2 | 359.1 | -25.1% | 1.022 | 1.340% |
| comet-space | 292.9 | 230.2 | -21.4% | 0.215 | 0.396% |
| comet-far | 137.9 | 118.2 | -14.2% | 0.001 | 0.001% |
| comet-night | 332.2 | 268.5 | -19.2% | 0.180 | 0.230% |
| jupiter-jump | 119.2 | 114.5 | -3.9% | 0.001 | 0.002% |
| jupiter-low | 245.0 | 237.4 | -3.1% | 0.002 | 0.008% |
| jupiter-high | 254.0 | 243.7 | -4.1% | 0.002 | 0.005% |
| jupiter-edge | 216.2 | 207.4 | -4.0% | 0.002 | 0.008% |
| jupiter-space | 235.5 | 221.4 | -6.0% | 0.002 | 0.005% |
| jupiter-far | 189.0 | 175.9 | -6.9% | 0.004 | 0.014% |
| jupiter-night | 221.8 | 200.2 | -9.8% | 0.003 | 0.007% |
| saturn-low | 246.2 | 228.7 | -7.1% | 0.002 | 0.007% |
| saturn-high | 261.4 | 239.5 | -8.4% | 0.001 | 0.002% |
| saturn-edge | 214.6 | 196.2 | -8.6% | 0.002 | 0.009% |
| saturn-space | 217.0 | 204.4 | -5.8% | 0.002 | 0.007% |
| saturn-far | 201.9 | 184.1 | -8.8% | 0.002 | 0.004% |
| saturn-night | 212.9 | 193.4 | -9.1% | 0.003 | 0.009% |
| uranus-low | 255.0 | 231.5 | -9.2% | 0.001 | 0.003% |
| uranus-high | 267.2 | 243.2 | -9.0% | 0.002 | 0.004% |
| uranus-edge | 218.9 | 223.9 | +2.3% | 0.002 | 0.007% |
| uranus-space | 200.9 | 191.4 | -4.7% | 0.002 | 0.005% |
| uranus-far | 176.5 | 171.9 | -2.6% | 0.007 | 0.015% |
| uranus-night | 210.5 | 203.3 | -3.4% | 0.006 | 0.022% |
| neptune-low | 270.7 | 245.6 | -9.3% | 0.003 | 0.009% |
| neptune-high | 271.1 | 247.4 | -8.8% | 0.001 | 0.002% |
| neptune-edge | 243.8 | 229.4 | -5.9% | 0.001 | 0.005% |
| neptune-space | 204.2 | 196.1 | -3.9% | 0.001 | 0.004% |
| neptune-far | 176.7 | 159.5 | -9.7% | 0.003 | 0.009% |
| neptune-night | 222.6 | 205.2 | -7.8% | 0.007 | 0.025% |
| sun-jump | 124.9 | 112.9 | -9.6% | 0.000 | 0.000% |
| sun-arrive | 254.9 | 239.0 | -6.2% | 0.001 | 0.005% |
| sun-3000km | 497.9 | 532.0 | +6.8% | 0.002 | 0.008% |
| sun-60000km | 356.4 | 316.9 | -11.1% | 0.002 | 0.009% |
| hole-arrive | 103.7 | 96.4 | -7.0% | 0.001 | 0.002% |
| nebula-arrive | 92.4 | 77.2 | -16.4% | 0.001 | 0.003% |
| pulsar-arrive | 310.0 | 285.1 | -8.0% | 0.005 | 0.010% |
| pillars-arrive | 531.2 | 271.4 | -48.9% | 0.000 | 0.001% |
| All | 19973 | 17764 | -11.1% | | |

## By part, added up over all stops

```
   9583.8 ->    8967.7 ms   -6.4%  picture <- the worlds
   2488.9 ->    2174.3 ms  -12.6%  picture <- pass atmo
   2268.1 ->    2013.0 ms  -11.2%  picture <- pass final
   2094.2 ->    1596.1 ms  -23.8%  picture <- the ship
    791.4 ->     768.3 ms   -2.9%  picture <- pass fxaa
    588.9 ->     447.7 ms  -24.0%  picture <- pass down
    587.9 ->     297.3 ms  -49.4%  picture <- picture/post: pass
    454.9 ->     436.2 ms   -4.1%  picture <- pass up
    266.5 ->     264.2 ms   -0.8%  picture <- pass plain
    211.5 ->     219.9 ms   +4.0%  picture <- pass cloud
    202.0 ->     184.5 ms   -8.7%  picture <- pass hyper
    155.2 ->     117.2 ms  -24.5%  picture <- mach bends
     42.2 ->      35.9 ms  -15.0%  picture <- mach shade
     24.0 ->      25.0 ms   +4.0%  picture <- pass put
```
