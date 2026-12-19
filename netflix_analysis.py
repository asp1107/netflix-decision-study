times = [15, 30, 1]

print("Decision times:", times)
print("Fastest:", min(times), "minutes")
print("Slowest:", max(times), "minutes")

average = sum(times) / len(times)
print("Average:", average, "minutes")
import statistics

print("Median:", statistics.median(times), "minutes")
print(f"Average rounded: {average:.1f} minutes")

gave_up = [True, True, False]
print("Gave up:", sum(gave_up), "out of", len(gave_up))
participants = [
    {"name": "Friend 1", "time": 15, "gave_up": True, "quote": "What do we have. We'll search something on insta"},
    {"name": "Friend 2", "time": 30, "gave_up": True, "quote": "What do we have. What we'll watch?"},
    {"name": "Friend 3", "time": 1, "gave_up": False, "quote": "lets watch this"},
]

for p in participants:
    status = "gave up" if p["gave_up"] else "decided"
    print(f'{p["name"]}: {p["time"]} min, {status} — "{p["quote"]}"')
    def summarise(times):
        return {
            "average": round(sum(times) / len(times), 1),
            "median": statistics.median(times),
            "count": len(times),
    }
    gave_up_times = [p["time"] for p in participants if p["gave_up"]]
decided_times = [p["time"] for p in participants if not p["gave_up"]]

print("Gave up group:", summarise(gave_up_times))
print("Decided group:", summarise(decided_times))