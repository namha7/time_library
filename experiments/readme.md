This folder contains conducted experiments, with each folder being an isolated experiments. The base folder `base files do not change` contains the necessary files for running a new experiment and therefore should not be changed. 


|File|What it does|
|---|---|
|`sim.conf`|define simulated clock|
|`client_ntp.conf`|config for `ntpd` client + its sources and stats logging|
|`run.sh`|start simulator, NTP server, NTP client|
|`client_ntp.conf`|config for `ntpd` client + its sources and stats logging|
|`plot_client_offset.py`|plot client clock error from `offset.log`|


|Setting|File|What it does|
|---|---|---|
|`node2_offset`|`sim.conf` |Client's clock offset (in seconds)|
|`node2_freq`|`sim.conf` |client clock frequency error|
|`node1_delay2`|`sim.conf` |Network latency Server --> Client (in seconds)|
|`node2_delay1`|`sim.conf` |Network latency Client --> Server (in seconds)|
|`server [IP]`|`client_ntp.conf` |NTP source|
|`tos maxdist ...`|`client_ntp.conf` |synchronization-distance threshold for NTP source selection|



Output Files

|File|Description|
|-|-|
|`offset.log`|Clock errors relative to the simulated time; line 1 represents second 0, line 2 = second 1 etc. |
|`freq.log`|clock frequency errors (with clock adjustments)|
|`peerstats`|NTP stats per soruce: timestamp, source address, status, estimated offset, round-trip delay, dispersion, jitter|
|`loopstats`|NTP clock-control statistics + estimated offset and frequency adjustment|
|`offset_extended.log`|Replay input generated from clock errors and NTP stats, includes reconstructed uncertainty values|
|`run.log`|Program output|

