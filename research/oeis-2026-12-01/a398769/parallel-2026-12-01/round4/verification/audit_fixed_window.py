#!/usr/bin/env python3
"""Independent exact LP reconstruction and checks of the fixed-window argument.

No generator, model builder, optimizer, NumPy, SciPy, or SymPy is imported.
The unrestricted theorem is established by the accompanying human argument;
finite graph and quotient checks below audit arithmetic, not that quantifier.
"""

from collections import Counter, deque
from fractions import Fraction
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
THEORY = HERE.parent / "theory"
FILES = (
    "pair_potential_coprime10.json",
    "pair_potential_negative_mod20.json",
    "context_potential_memory2_coprime10.json",
    "context_potential_memory2.json",
)


def build_inequalities(memory, domain):
    """Construct symbolic path inequalities directly, keyed by their meaning."""
    rows = {}
    names = {"delta"}

    def insert(label, entries, upper):
        assert label not in rows
        row = Counter()
        for name, value in entries:
            names.add(name)
            row[name] += value
        rows[label] = ({n: v for n, v in row.items() if v}, upper)

    def alphabet(phase):
        if phase == 0:
            return (1, 3, 7, 9)
        if phase == 1 and domain == "negative_mod20":
            return (1, 3, 5, 7, 9)
        return tuple(range(10))

    def accepted(phase, context):
        return bool(context) and context[-1] != 0 and phase >= (2 if domain == "negative_mod20" else 1)

    def grow(context, digit):
        return (*context, digit)[-memory:]

    def edge(context, digit):
        key = context[-1] if context else -1
        return f"edge:{key}:{digit}" if memory == 1 else f"edge:{context}:{digit}"

    def ending(context):
        return f"terminal:{context[-1]}" if memory == 1 else f"terminal:{context}:{context[-1]}"

    def state_key(state, growth):
        if growth:
            phase, carry, inp, out = state
            if memory == 1:
                return (phase, carry, inp[-1] if inp else -1, out[-1] if out else -1)
            return (phase, carry, inp, out, inp[-1] if inp else -1, out[-1] if out else -1)
        phase, context = state
        if memory == 1:
            return (phase, context[-1] if context else -1)
        return (phase, context, context[-1] if context else -1)

    initial = (0, 0, (), ())
    initial_name = f"growth:{state_key(initial, True)}"
    pending, visited = deque([initial]), {initial}
    while pending:
        state = pending.popleft()
        phase, carry, inp, out = state
        key = state_key(state, True)
        source = f"growth:{key}"
        for digit in alphabet(phase):
            outgoing_carry, output_digit = divmod(3*digit + carry, 10)
            target_state = (min(2, phase+1), outgoing_carry,
                            grow(inp, digit), grow(out, output_digit))
            target = f"growth:{state_key(target_state, True)}"
            # output_cost - input_cost >= H(target)-H(source).
            insert(f"growth edge {key} input {digit}",
                   [(edge(inp, digit), 1), (edge(out, output_digit), -1),
                    (target, 1), (source, -1)], 0)
            if target_state not in visited:
                visited.add(target_state)
                pending.append(target_state)
        if accepted(phase, inp):
            # Include the possible final carry in the output boundary cost.
            entries = [("delta", 1), (source, -1), (initial_name, 1), (ending(inp), 1)]
            terminal_out = out
            if carry:
                assert carry in (1, 2)
                entries.append((edge(out, carry), -1))
                terminal_out = grow(out, carry)
            entries.append((ending(terminal_out), -1))
            insert(f"growth terminal {key}", entries, 0)
    growth_count = len(visited)

    for kind in ("lower", "upper"):
        initial = (0, ())
        initial_name = f"{kind}:{state_key(initial, False)}"
        pending, visited = deque([initial]), {initial}
        while pending:
            phase, context = state = pending.popleft()
            key = state_key(state, False)
            source = f"{kind}:{key}"
            for digit in alphabet(phase) if kind == "lower" else (1, 3):
                target_state = (min(2, phase+1), grow(context, digit))
                target = f"{kind}:{state_key(target_state, False)}"
                # Lower: edge >= L(next)-L(now). Upper: edge <= digit+U(next)-U(now).
                entries = [(edge(context, digit), -1), (target, 1), (source, -1)]
                if kind == "upper":
                    entries = [(name, -value) for name, value in entries]
                insert(f"{kind} edge {key} input {digit}", entries,
                       0 if kind == "lower" else digit)
                if target_state not in visited:
                    visited.add(target_state)
                    pending.append(target_state)
            if accepted(phase, context):
                entries = [(ending(context), -1), (source, -1), (initial_name, 1)]
                if kind == "upper":
                    entries = [(name, -value) for name, value in entries]
                insert(f"{kind} terminal {key}", entries, -1 if kind == "lower" else 0)
    return rows, names, growth_count


def check_lp(filename):
    path = THEORY / filename
    data = json.loads(path.read_text())
    memory = data.get("memory", 1)
    assert data.get("multiplier", 3) == 3
    rows, names, growth_count = build_inequalities(memory, data["domain"])
    assert len(rows) == data["inequalities"]
    assert len(names) == data["variables"]
    assert growth_count == data["growth_states"]
    primal = {name: Fraction(value) for name, value in data["rational_solution"].items()}
    assert set(primal) <= names
    for coefficients, upper in rows.values():
        assert sum(value*primal.get(name, 0) for name, value in coefficients.items()) <= upper

    accumulated = Counter()
    upper_bound = Fraction()
    seen_labels, seen_indices = set(), set()
    for entry in data["dual_certificate"]:
        label, index, value = entry["label"], entry["index"], Fraction(entry["weight"])
        assert label not in seen_labels and index not in seen_indices
        assert 0 <= index < len(rows) and value >= 0
        seen_labels.add(label)
        seen_indices.add(index)
        coefficients, upper = rows[label]
        upper_bound += value*upper
        for name, coefficient in coefficients.items():
            accumulated[name] += value*coefficient
    assert all(accumulated[name] == (1 if name == "delta" else 0) for name in names)
    assert upper_bound == primal["delta"] == Fraction(data["rational_delta"])
    assert upper_bound == Fraction(data["exact_delta_upper_bound"])
    return {"file": filename, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "reconstructed_variables": len(names), "reconstructed_inequalities": len(rows),
            "primal_checked": True, "dual_checked": True,
            "exact_optimum": str(upper_bound), "model_builder_imported": False}


def digits_fixed(value, width):
    result = []
    for _ in range(width):
        value, digit = divmod(value, 10)
        result.append(digit)
    assert value == 0
    return tuple(result)


def carry_output(ds, carry):
    output = []
    for digit in ds:
        carry, next_digit = divmod(3*digit+carry, 10)
        output.append(next_digit)
    return tuple(output), carry


def check_graph(memory):
    """Use explicit digit tuples and single-column multiplication."""
    base = 10**memory
    indegrees, input_counts, output_counts = Counter(), Counter(), Counter()

    def step(state, digit):
        ds, carry = state
        next_carry = (3*ds[0]+carry)//10
        return (ds[1:] + (digit,), next_carry)

    for number in range(base):
        block = digits_fixed(number, memory)
        for carry in range(3):
            state = (block, carry)
            flushed = state
            for _ in range(memory+1):
                flushed = step(flushed, 0)
            assert flushed == ((0,)*memory, 0)
            reached = step(flushed, (0, 4, 7)[carry])
            for digit in block:
                reached = step(reached, digit)
            assert reached == state
            for digit in range(10):
                window = block + (digit,)
                output, _ = carry_output(window, carry)
                input_counts[window] += 1
                output_counts[output] += 1
                indegrees[step(state, digit)] += 1
    assert len(indegrees) == 3*base and set(indegrees.values()) == {10}
    assert len(input_counts) == len(output_counts) == 10*base
    assert set(input_counts.values()) == set(output_counts.values()) == {3}
    for digit, carry, output in ((1, 0, 3), (3, 0, 9), (3, 1, 0)):
        state = ((digit,)*memory, carry)
        assert step(state, digit) == state
        assert carry_output((digit,)*(memory+1), carry) == ((output,)*(memory+1), carry)
    return {"memory": memory, "vertices": 3*base, "edges": 30*base,
            "explicit_reachability_paths_checked": True,
            "uniform_stationary_flow_checked": True,
            "uniform_window_counts_checked": True, "constant_cycles_checked": True}


def check_circular_examples():
    reports = []
    for t in range(1, 7):
        length = 3**t
        target = 10**length-1
        quotient, remainder = divmod(target, 3**t)
        assert remainder == 0
        removed = length-len(str(quotient))
        assert Fraction(10)**(removed-1) < 3**t < 10**(removed+1)
        windows_checked = 0
        current = quotient
        for _ in range(t):
            assert current % 20 in (11, 13, 17, 19)
            ds = digits_fixed(current, length)
            output, terminal_carry = carry_output(ds, 0)
            assert terminal_carry == 0 and output == digits_fixed(3*current, length)
            carries, carry = [], 0
            for digit in ds:
                carries.append(carry)
                carry = (3*digit+carry)//10
            assert carry == 0
            for memory in (1, 2, 3):
                if memory >= length:
                    continue
                for position in range(length):
                    inp = tuple(ds[(position+j) % length] for j in range(memory+1))
                    out = tuple(output[(position+j) % length] for j in range(memory+1))
                    assert carry_output(inp, carries[position])[0] == out
                    windows_checked += 1
            current *= 3
        assert current == target and current % 20 in (11, 13, 17, 19)
        reports.append({"t": t, "padded_length": length, "removed_leading_zeros": removed,
                        "circular_windows_checked": windows_checked})
    return reports


def check_explicit_pair_witness():
    """Exact interval check, covering every positive real leading mantissa."""
    corrections = dict(enumerate((0, 1, 2, 2, 2, 3, 3, 3, 4), 1))
    transitions = []
    for first in range(1, 10):
        for increase in (0, 1):
            for next_first in range(1, 10):
                lower = max(3*first, next_first*10**increase)
                upper = min(3*(first+1), (next_first+1)*10**increase)
                if lower < upper:
                    gain = Fraction(increase) + Fraction(corrections[next_first]-corrections[first], 5)
                    assert gain >= Fraction(2, 5)
                    transitions.append({"input_leading_digit": first, "length_increase": increase,
                                        "output_leading_digit": next_first, "gain": str(gain)})
    assert min(Fraction(t["gain"]) for t in transitions) == Fraction(2, 5)
    assert all(value >= 0 for value in corrections.values())
    assert corrections[1] == 0 and Fraction(corrections[3], 5) <= 2
    return {"definition": "decimal_length(n) + b(leading_digit(n))/5",
            "b_values_for_digits_1_to_9": list(corrections.values()),
            "minimum_exact_gain": "2/5", "transitions": transitions,
            "all_positive_integers_covered_by_mantissa_intervals": True}


def main():
    report = {
        "status": "independent_exact_arithmetic_checks_passed",
        "fixed_window_proof_sha256": hashlib.sha256(
            (THEORY / "fixed_window_obstruction.md").read_bytes()).hexdigest(),
        "auditor_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "lp_certificates": [check_lp(name) for name in FILES],
        "finite_graph_checks": [check_graph(k) for k in (1, 2, 3)],
        "circular_examples": check_circular_examples(),
        "explicit_pair_witness": check_explicit_pair_witness(),
        "unrestricted_theorem_kernel_checked": False,
        "finite_samples_prove_unrestricted_theorem": False,
        "original_conjecture_proved": False,
    }
    (HERE / "fixed-window-independent-audit.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"status": report["status"],
                      "exact_lp_optima": [c["exact_optimum"] for c in report["lp_certificates"]],
                      "graph_memories": [1, 2, 3], "circular_examples": 6}, indent=2))


if __name__ == "__main__":
    main()
