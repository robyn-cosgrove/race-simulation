# Race Simulator 
A python project that simulates a Formual 1 race with typre wear, fuel usage, pit stops and lap times 
It model how pit stop strategies affect the total race time over multiple laps.

# Features 
- Simulates 20 laps of a race 
- Models tyre wear, fuel comsuption, and pit stop resets
- Output laps time, tyre/fuel status, and final race result
- Simple to customise for different strategies 

# How it Works: Lap time calculation:
lap_time = base_time + tyre_penalty + fuel_penalty + random_variation
penalties:
  - tyre wear adds +0.2s per wear unit
  - Fule weight penality reduces as the car burns fuel
Pit Stops:
   - add a foxed 20 second penalty
   - reset tyres and refuel to max

Example Output
Lap 1: 80.45s (Tyre wear: 7, Fuel left: 95)
...
--> Pit stop! (+20s)
Lap 8: 82.23s (Tyre wear: 7, Fuel left: 95)

Race finished!
Total time: 1700.52 seconds

# How to Run 
```bash
git clone https://github.com/robyn-cosgrove/f1-race-strategy-simulator.git
cd f1-race-strategy-simulator
python race_simulation.py

