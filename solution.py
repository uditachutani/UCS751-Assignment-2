"""UCS751 Assignment 2 -- Udita Chutani (102303581).

Python 3.10+, standard library only. Run: python solution.py
"""
import csv
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def inventory_simulation():
    demand = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
    lead = {4: 1, 8: 2, 12: 0}
    on_hand, pending, rows = 12, {}, []
    for day, requested in enumerate(demand, 1):
        received = pending.pop(day, 0)
        beginning = on_hand + received
        satisfied = min(beginning, requested)
        lost = requested - satisfied
        on_hand = beginning - satisfied
        order, arrival = 0, None
        if day % 4 == 0:
            inventory_position = on_hand + sum(pending.values())
            order = max(0, 12-inventory_position)
            if order:
                arrival = day + lead[day] + 1
                pending[arrival] = pending.get(arrival, 0) + order
        rows.append(dict(day=day, received=received, beginning=beginning,
                         demand=requested, satisfied=satisfied, ending=on_hand,
                         lost=lost, order=order, lead=lead.get(day, "-"),
                         arrival_day=arrival if arrival is not None else "-"))
        assert beginning == satisfied + on_hand
        assert requested == satisfied + lost
    total_lost = sum(r["lost"] for r in rows)
    inventory_days = sum(r["ending"] for r in rows)
    order_count = sum(r["order"] > 0 for r in rows)
    assert 12 + sum(r["received"] for r in rows) == sum(demand)-total_lost+on_hand
    return rows, dict(total_demand=sum(demand), satisfied=sum(demand)-total_lost,
                      lost=total_lost, ending_inventory_sum=inventory_days,
                      average_ending_inventory=inventory_days/12,
                      service_level=(sum(demand)-total_lost)/sum(demand),
                      number_of_orders=order_count, ordering_cost=120*order_count,
                      holding_cost=3*inventory_days, shortage_cost=25*total_lost,
                      total_cost=120*order_count+3*inventory_days+25*total_lost,
                      outstanding_orders=pending)


def random_number_tests():
    values = [0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
              0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28]
    counts = [sum(min(int(x*4), 3) == j for x in values) for j in range(4)]
    assert sum(counts) == len(values)
    chi_rows = [dict(interval=f"[{j/4:.2f}, {(j+1)/4:.2f}"+( "]" if j == 3 else ")"),
                     observed=c, expected=5, contribution=(c-5)**2/5)
                for j, c in enumerate(counts)]
    chi = sum(r["contribution"] for r in chi_rows)
    assert all(a != b for a, b in zip(values, values[1:]))
    signs = ["+" if b > a else "-" for a, b in zip(values, values[1:])]
    runs = 1 + sum(a != b for a, b in zip(signs, signs[1:]))
    n = len(values)
    expected_runs = (2*n-1)/3
    variance_runs = (16*n-29)/90
    z = (runs-expected_runs)/math.sqrt(variance_runs)
    sign_rows = [dict(comparison=i+1, current=a, next=b, sign=s)
                 for i, (a, b, s) in enumerate(zip(values, values[1:], signs))]
    return chi_rows, sign_rows, dict(counts=counts, chi_square=chi, chi_critical=7.815,
                                    chi_reject=chi>7.815, signs=" ".join(signs), runs=runs,
                                    expected_runs=expected_runs, variance_runs=variance_runs,
                                    Z=z, runs_reject=abs(z)>1.96)


def variates():
    radius = math.sqrt(-2*math.log(0.25))
    z = [radius*math.cos(2*math.pi*0.60), radius*math.sin(2*math.pi*0.60)]
    threshold, product, trace = math.exp(-1.5), 1.0, []
    poisson = None
    for k, u in enumerate([0.45, 0.72, 0.90, 0.55], 1):
        product *= u
        trace.append(dict(k=k, uniform=u, product=product, threshold=threshold))
        if product <= threshold:
            poisson = k-1
            break
    if poisson is None:
        raise ValueError("The provided uniform stream was exhausted before stopping.")
    return trace, dict(standard_normal=z, scaled_normal=[50+8*x for x in z], poisson=poisson)


def traffic_update():
    positions, speeds = [1, 5, 9], [3, 2, 4]
    rows = []
    for i, (pos, speed) in enumerate(zip(positions, speeds)):
        gap = (positions[(i+1) % 3]-pos-1) % 12
        accelerated = min(speed+1, 4)
        braked = min(accelerated, gap)
        randomized = max(0, braked-1) if i == 1 else braked
        rows.append(dict(vehicle=i+1, position=pos, initial_speed=speed, gap=gap,
                         accelerated=accelerated, braked=braked, randomized=randomized,
                         final_position=(pos+randomized) % 12))
    assert len({r["final_position"] for r in rows}) == 3
    return rows


def ticket_machine():
    # Terminal states emit once on entry. The next coin starts a new transaction.
    states = [0, 5, 10, 15, 20, 25]
    rows = [dict(state=f"q{s}", coin_5=f"q{5 if s>=20 else s+5}",
                 coin_10=f"q{10 if s>=20 else s+10}",
                 pass_output=int(s>=20), change=5 if s==25 else 0) for s in states]
    # Exhaustively verify each possible one-transaction path conserves payment.
    def verify(credit):
        for coin in (5, 10):
            total = credit+coin
            if total >= 20:
                assert total in (20, 25) and total-20 in (0, 5)
            else:
                verify(total)
    verify(0)
    return rows


def batch_ci():
    means = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
    mean = statistics.mean(means)
    variance = statistics.variance(means)
    se = math.sqrt(variance/len(means))
    h = 2.365*se
    return dict(mean=mean, sum_squared_deviations=sum((x-mean)**2 for x in means),
                sample_variance=variance, sample_sd=math.sqrt(variance), standard_error=se,
                half_width=h, lower=mean-h, upper=mean+h)


def write_csv(name, rows):
    with (ROOT / "results" / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    (ROOT / "results").mkdir(exist_ok=True)
    inventory, metrics = inventory_simulation()
    chi, signs, tests = random_number_tests()
    poisson, generated = variates()
    traffic, ticket = traffic_update(), ticket_machine()
    result = dict(inventory=metrics, random_tests=tests, variates=generated,
                  traffic=traffic, batch_ci=batch_ci())
    for name, rows in [("inventory.csv", inventory), ("chi_square.csv", chi),
                       ("runs.csv", signs), ("poisson.csv", poisson),
                       ("traffic.csv", traffic), ("ticket_machine.csv", ticket)]:
        write_csv(name, rows)
    (ROOT / "results" / "summary.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    print("All inventory conservation, bin-count, collision, and ticket checks passed.")


if __name__ == "__main__":
    main()
