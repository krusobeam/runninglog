# === Stage 16: Слияние записей ===
# Project: RunningLog
def merge_runs(run1, run2, keys):
    """Объединяет две записи «пробежка» с выбором победителя для каждого поля.

    keys - список полей, для которых нужно выбрать победителя.
    Для каждого поля определяется функция-селектор, которая возвращает
    значение из run1 или run2 в зависимости от результата сравнения.
    """
    def make_selector(field, mode):
        def selector(a, b):
            if mode == 'first':
                return a
            elif mode == 'second':
                return b
            elif mode == 'min':
                return a if a <= b else b
            elif mode == 'max':
                return a if a >= b else b
            elif mode == 'sum':
                return a + b
            else:
                raise ValueError(f"Неизвестный режим: {mode}")
        return selector

    merged = dict(run1)
    for field in keys:
        if field not in run1 or field not in run2:
            raise KeyError(f"Поле '{field}' отсутствует в одной из записей")
        selector = make_selector(field, merged.pop(field, None))
        merged[field] = selector(run1[field], run2[field])
    return merged


def merge_by_distance(run1, run2, keys, distance_mode='min'):
    """Объединяет две пробежки, выбирая победителя по дистанции и объединяя поля."""
    if distance_mode == 'min':
        winner = run1 if run1['distance'] <= run2['distance'] else run2
        loser = run2 if winner is run1 else run1
    else:
        raise ValueError(f"Неизвестный режим для дистанции: {distance_mode}")

    merged = merge_runs(winner, loser, keys)
    return merged


def best_run_by_tempo(run1, run2, keys):
    """Находит лучшую пробежку по темпу и объединяет её с другой."""
    if 'tempo' not in keys:
        raise ValueError("Поле 'tempo' должно быть указано в keys")
    tempo_mode = 'min' if 'tempo' in keys else 'max'
    winner = run1 if run1['tempo'] <= run2['tempo'] else run2
    loser = run2 if winner is run1 else run1
    merged = merge_runs(winner, loser, keys)
    return merged


def merge_runs_with_pace(run1, run2, keys, pace_mode='min'):
    """Объединяет пробежки с выбором победителя по темпу (pace)."""
    if 'pace' not in keys:
        raise ValueError("Поле 'pace' должно быть указано в keys")
    winner = run1 if run1['pace'] <= run2['pace'] else run2
    loser = run2 if winner is run1 else run1
    merged = merge_runs(winner, loser, keys)
    return merged


def segment_between(running_log, start_km, end_km):
    """Извлекает отрезки пробежки между start_km и end_km."""
    segments = []
    for i in range(len(running_log) - 1):
        if start_km <= running_log[i]['distance'] and running_log[i]['distance'] <= end_km:
            segment = {
                'start_km': running_log[i]['distance'],
                'end_km': running_log[i + 1]['distance'],
                'distance': running_log[i + 1]['distance'] - running_log[i]['distance'],
                'time': running_log[i + 1]['time'] - running_log[i]['time'],
                'tempo': (running_log[i + 1]['time'] - running_log[i]['time']) / \
                    (running_log[i + 1]['distance'] - running_log[i]['distance'])
            }
            segments.append(segment)
    return segments


def average_tempo(segments):
    """Вычисляет средний темп по всем отрезкам."""
    if not segments:
        return 0
    total_time = sum(seg['time'] for seg in segments)
    total_distance = sum(seg['distance'] for seg in segments)
    if total_distance == 0:
        return 0
    return total_time / total_distance


def pace_to_tempo(pace):
    """Конвертирует темп (минута на км) в секунду на 100 метров."""
    return int(pace * 10)
