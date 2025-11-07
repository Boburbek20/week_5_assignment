def add_racer(racers, lap_times, new_racer, new_time):
    racers.append(new_racer)
    lap_times.append(new_time)

def disqualify_racer(racers, lap_times, racer_to_disqualify):
    if racer_to_disqualify in racers:
        index = racers.index(racer_to_disqualify)
        racers.pop(index)
        lap_times.pop(index)
        return True
    return False

def get_fastest_laps(racers, lap_times, count):
    fastest_racers = []
    lap_times_copy = lap_times[:]
    racers_copy = racers[:]
    for _ in range(count):
        min_time = min(lap_times_copy)
        min_index = lap_times_copy.index(min_time)
        fastest_racers.append(racers_copy[min_index])
        lap_times_copy.pop(min_index)
        racers_copy.pop(min_index)
    
    return fastest_racers

def manage_race_results(initial_racers, initial_times, new_racer_data, racer_to_disqualify, top_count):
    racers = initial_racers[:]
    lap_times = initial_times[:]
    new_racer, new_time = new_racer_data
    add_racer(racers, lap_times, new_racer, new_time)
    disqualify_racer(racers, lap_times, racer_to_disqualify)
    fastest_racers = get_fastest_laps(racers, lap_times, top_count)
    return racers, fastest_racers

racers = ["Axel", "Blaze", "Cruz", "Dash", "Echo"]
times = [95.42, 94.88, 96.10, 95.90, 94.99]
new_racer = ["Fang", 94.50]
disqualify_name = "Dash"
count = 3
final_racers, fastest_list = manage_race_results(racers, times, new_racer, disqualify_name, count)

print("Final racers list:", final_racers)
print("Fastest racers:", fastest_list)
