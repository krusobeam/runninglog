# === Stage 12: Группировка ===
# Project: RunningLog
def group_by_distance(runners):
    groups = {}
    for run in runners:
        distance = run['distance']
        groups.setdefault(distance, []).append(run)
    return groups


def count_in_groups(runners):
    grouped = group_by_distance(runners)
    counts = {}
    for distance, runs in grouped.items():
        counts[distance] = len(runs)
    return counts


def summarize_distance(runners):
    result = {}
    for run in runners:
        distance = run['distance']
        if distance not in result:
            result[distance] = {'count': 0, 'runs': []}
        result[distance]['count'] += 1
        result[distance]['runs'].append(run)
    return result


if __name__ == '__main__':
    sample_runs = [
        {'date': '2024-01-01', 'distance': 5.0, 'time': 2700, 'shoe': 'Nike'},
        {'date': '2024-01-02', 'distance': 10.0, 'time': 5400, 'shoe': 'Adidas'},
        {'date': '2024-01-03', 'distance': 5.0, 'time': 2800, 'shoe': 'Nike'},
        {'date': '2024-01-04', 'distance': 10.0, 'time': 5500, 'shoe': 'Adidas'},
        {'date': '2024-01-05', 'distance': 5.0, 'time': 2600, 'shoe': 'Nike'},
    ]
    print(count_in_groups(sample_runs))
