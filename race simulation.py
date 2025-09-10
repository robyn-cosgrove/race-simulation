import random

# Car settings
MAX_TYRE_WEAR = 100
MAX_FUEL = 100
LAPS = 20
PIT_STOP_TIME = 20  # seconds lost during pit stop
FUEL_PER_LAP = 5
TYRE_WEAR_PER_LAP = 7
BASE_LAP_TIME = 80  # base lap time in seconds

# Strategy: pit every X laps
PIT_EVERY = 7

class Car:
    def __init__(self):
        self.tyre_wear = 0
        self.fuel = MAX_FUEL
        self.total_time = 0
        self.lap_times = []

    def do_lap(self, lap_num):
        # Calculate lap time penalty due to tyre wear and fuel weight
        tyre_penalty = self.tyre_wear * 0.2
        fuel_penalty = (MAX_FUEL - self.fuel) * 0.05
        lap_time = BASE_LAP_TIME + tyre_penalty + fuel_penalty + random.uniform(-1, 1)

        self.lap_times.append(lap_time)
        self.total_time += lap_time

        self.tyre_wear += TYRE_WEAR_PER_LAP
        self.fuel -= FUEL_PER_LAP

        print(f"Lap {lap_num+1}: {lap_time:.2f}s (Tyre wear: {self.tyre_wear}, Fuel left: {self.fuel})")

    def pit_stop(self):
        print(f"--> Pit stop! (+{PIT_STOP_TIME}s)")
        self.total_time += PIT_STOP_TIME
        self.tyre_wear = 0
        self.fuel = MAX_FUEL

def simulate_race():
    car = Car()
    for lap in range(LAPS):
        # Pit strategy: pit every PIT_EVERY laps
        if lap > 0 and lap % PIT_EVERY == 0:
            car.pit_stop()
        car.do_lap(lap)

    print("\nRace finished!")
    print(f"Total time: {car.total_time:.2f} seconds")
    print("Lap times:", [f"{t:.2f}s" for t in car.lap_times])

if __name__ == "__main__":
    simulate_race()
