from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/simulate', methods=['POST'])
def simulate():
    data = request.json
    algo = data['algo']
    processes = data['processes']
    quantum = int(data.get('quantum', 2))

    for p in processes:
        p['arrival'] = int(p['arrival'])
        p['burst'] = int(p['burst'])
        p['priority'] = int(p.get('priority', 1))

    if algo == 'fcfs':
        timeline = fcfs(processes)
    elif algo == 'sjf':
        timeline = sjf(processes)
    elif algo == 'rr':
        timeline = round_robin(processes, quantum)
    elif algo == 'priority':
        timeline = priority_sched(processes)
    else:
        return jsonify({'error': 'Unknown algorithm'}), 400

    stats = compute_stats(processes, timeline)
    return jsonify({'timeline': timeline, 'stats': stats})


def fcfs(procs):
    sorted_procs = sorted(procs, key=lambda p: p['arrival'])
    t = 0
    timeline = []
    for p in sorted_procs:
        t = max(t, p['arrival'])
        timeline.append({'id': p['id'], 'start': t, 'end': t + p['burst']})
        t += p['burst']
    return timeline


def sjf(procs):
    remaining = [p.copy() for p in procs]
    t = 0
    timeline = []
    while remaining:
        avail = [p for p in remaining if p['arrival'] <= t]
        if not avail:
            t = min(p['arrival'] for p in remaining)
            continue
        p = min(avail, key=lambda x: x['burst'])
        remaining.remove(p)
        timeline.append({'id': p['id'], 'start': t, 'end': t + p['burst']})
        t += p['burst']
    return timeline


def round_robin(procs, quantum):
    remaining = [dict(p, rem=p['burst']) for p in procs]
    remaining.sort(key=lambda p: p['arrival'])
    t = 0
    timeline = []
    queue = []
    arrived = set()

    for p in remaining:
        if p['arrival'] <= 0:
            queue.append(p)
            arrived.add(p['id'])

    if not queue:
        t = remaining[0]['arrival']
        queue.append(remaining[0])
        arrived.add(remaining[0]['id'])

    while queue:
        p = queue.pop(0)
        exec_time = min(quantum, p['rem'])
        timeline.append({'id': p['id'], 'start': t, 'end': t + exec_time})
        t += exec_time
        p['rem'] -= exec_time

        for r in remaining:
            if r['id'] not in arrived and r['arrival'] <= t:
                queue.append(r)
                arrived.add(r['id'])

        if p['rem'] > 0:
            queue.append(p)

    return timeline


def priority_sched(procs):
    remaining = [p.copy() for p in procs]
    t = 0
    timeline = []
    while remaining:
        avail = [p for p in remaining if p['arrival'] <= t]
        if not avail:
            t = min(p['arrival'] for p in remaining)
            continue
        p = min(avail, key=lambda x: x['priority'])
        remaining.remove(p)
        timeline.append({'id': p['id'], 'start': t, 'end': t + p['burst']})
        t += p['burst']
    return timeline


def compute_stats(procs, timeline):
    stats = {p['id']: {'arrival': p['arrival'], 'burst': p['burst'], 'start': float('inf'), 'finish': 0} for p in procs}
    for seg in timeline:
        stats[seg['id']]['start'] = min(stats[seg['id']]['start'], seg['start'])
        stats[seg['id']]['finish'] = max(stats[seg['id']]['finish'], seg['end'])

    results = []
    total_wait = 0
    total_tat = 0
    for pid, s in stats.items():
        tat = s['finish'] - s['arrival']
        wait = tat - s['burst']
        total_wait += wait
        total_tat += tat
        results.append({
            'id': pid,
            'arrival': s['arrival'],
            'burst': s['burst'],
            'start': s['start'],
            'finish': s['finish'],
            'waiting': wait,
            'turnaround': tat
        })

    n = len(procs)
    total_time = max(s['end'] for s in timeline)
    cpu_busy = sum(s['end'] - s['start'] for s in timeline)

    return {
        'processes': results,
        'avg_waiting': round(total_wait / n, 2),
        'avg_turnaround': round(total_tat / n, 2),
        'cpu_utilization': round(cpu_busy / total_time * 100, 2),
        'throughput': round(n / total_time, 3)
    }


if __name__ == '__main__':
    print("Starting CPU Scheduling Visualizer...")
    print("Open your browser at: http://127.0.0.1:5000")
    app.run(debug=True)
