# NTP Base Test without added delay

Date: 07/12/2026

## Goal

## Configuration

`sim.conf`
```
node2_offset = 0.1
node2_freq = 0
node1_delay2 = (+ 0.001)
node2_delay1 = (+ 0.001)
```

`server.conf`
```
pidfile /tmp/chronyd-server.pid
local stratum 1
allow
```

`client_ntp.conf`
```
pidfile /tmp/ntpd-client.pid
server 192.168.123.1 
statsdir ./
statistics loopstats peerstats
filegen peerstats file peerstats type none enable
filegen loopstats file loopstats type none enable
```


## Result

Client Clock starts 100ms ahead. After around 500 seconds, the clock steps to around 0ms. 


## Evaluation

- simple conditions