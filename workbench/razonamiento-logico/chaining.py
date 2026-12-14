#!/usr/bin/env python3
"""Tarea 9 - Forward and backward chaining over definite clauses (AIMA ch. 9).

Usage:
    python chaining.py                    # library KB, colored output
    python chaining.py -o results.txt     # save the report as plain text
    python chaining.py --kb other.yaml    # any KB in the same YAML format

Needs PyYAML:  pip install pyyaml

Atoms are tuples: Estudiante(Ana) -> ("Estudiante", "Ana").
Variables start with a lowercase letter, constants with an uppercase one.
"""
import argparse
import contextlib
import itertools
import os
import sys
from collections import namedtuple

import yaml

Rule = namedtuple("Rule", "id body head")

# What-if experiment from the report: add this fact and ask the query again.
WHAT_IF_FACT = "TieneCredencial(Luis)"
WHAT_IF_QUERY = "AccesoNoche(Luis)"

BOLD, DIM, RED, GREEN, CYAN, RESET = "\033[1m", "\033[2m", "\033[31m", "\033[32m", "\033[36m", "\033[0m"


def disable_colors():
    """Blank out the ANSI codes so saved/redirected output is plain text."""
    global BOLD, DIM, RED, GREEN, CYAN, RESET
    BOLD = DIM = RED = GREEN = CYAN = RESET = ""


# ------------------------------------------------------------------ atoms ---
def parse_atom(text):
    """'Estudiante(Ana)' -> ('Estudiante', 'Ana'); 'Sells(x, y)' -> ('Sells', 'x', 'y')."""
    text = text.strip()
    pred, rest = text.split("(", 1)
    args = [a.strip() for a in rest.rstrip(")").split(",")]
    return (pred.strip(), *args)


def fmt(atom):
    return f"{atom[0]}({', '.join(atom[1:])})"


def is_var(term):
    return term[0].islower()


def load_kb(path):
    """Read facts, rules (order preserved) and queries from a YAML file."""
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    facts = [parse_atom(a) for a in data["facts"]]
    rules = [Rule(r["id"], [parse_atom(a) for a in r["if"]], parse_atom(r["then"]))
             for r in data["rules"]]
    queries = [parse_atom(q) for q in data.get("queries", [data.get("query")])]
    return facts, rules, queries


# ------------------------------------------------------------ unification ---
def walk(term, theta):
    """Follow variable bindings in theta until reaching a constant or a free variable."""
    while is_var(term) and term in theta:
        term = theta[term]
    return term


def subst(atom, theta):
    """Apply the substitution theta to every argument of an atom."""
    return (atom[0], *[walk(a, theta) for a in atom[1:]])


def unify(a, b, theta):
    """Unify two atoms under theta. Returns the extended substitution, or None."""
    if a[0] != b[0] or len(a) != len(b):
        return None
    theta = dict(theta)
    for x, y in zip(a[1:], b[1:]):
        x, y = walk(x, theta), walk(y, theta)
        if x == y:
            continue
        if is_var(x):
            theta[x] = y
        elif is_var(y):
            theta[y] = x
        else:
            return None
    return theta


# -------------------------------------------------------- forward chaining ---
def match_all(premises, facts, theta):
    """Yield every substitution that satisfies all premises, in order.

    Premises are unified left to right, trying facts in the order they appear.
    """
    if not premises:
        yield theta
        return
    first = subst(premises[0], theta)
    for fact in facts:
        t = unify(first, fact, theta)
        if t is not None:
            yield from match_all(premises[1:], facts, t)


def forward_chain(facts, rules):
    """Data-driven inference: derive EVERY consequence until nothing new appears.

    Each round scans the rules in table order against the facts known at the
    START of the round; atoms derived during the round only become usable in
    the next one. Stops after a round that produces nothing new.

    Returns (known_facts, rounds) where rounds[i] is the list of
    (rule_id, theta, new_atom) that fired in round i+1.
    """
    known = list(facts)
    rounds = []
    while True:
        snapshot = list(known)
        fired = []
        for rule in rules:
            for theta in match_all(rule.body, snapshot, {}):
                head = subst(rule.head, theta)
                if head not in known:  # also covers atoms added earlier this round
                    known.append(head)
                    fired.append((rule.id, theta, head))
        rounds.append(fired)
        if not fired:
            return known, rounds


def answer_from_facts(query, known):
    """Unify the query with the facts; the first match (in fact order) wins."""
    for fact in known:
        if unify(query, fact, {}) is not None:
            return fact
    return None


# ------------------------------------------------------- backward chaining ---
class Ctx:
    """Shared state of one backward-chaining run: KB, trace lines, rename counter."""

    def __init__(self, facts, rules):
        self.facts, self.rules = facts, rules
        self.lines = []
        self.counter = itertools.count(1)

    def log(self, depth, text):
        self.lines.append("    " * depth + text)

    def rename(self, rule):
        """Fresh variables for each use of a rule (x -> x_1, x_2, ...)."""
        n = next(self.counter)
        ren = lambda atom: (atom[0], *[f"{a}_{n}" if is_var(a) else a for a in atom[1:]])
        return Rule(rule.id, [ren(p) for p in rule.body], ren(rule.head))


def bc_or(goal, theta, stack, ctx, depth):
    """Prove ONE goal: try the facts first, then each rule in table order.

    A generator of substitutions (so callers can backtrack). If the goal is
    already on the goal stack the path is cut, which prevents cycles.
    """
    g = subst(goal, theta)
    if g in stack:
        ctx.log(depth, f"{RED}⟳ {fmt(g)} is already on the goal stack, cut{RESET}")
        return
    ctx.log(depth, f"{BOLD}? {fmt(g)}{RESET}")
    found = False
    for fact in ctx.facts:
        t = unify(g, fact, theta)
        if t is not None:
            found = True
            ctx.log(depth, f"  {GREEN}✓ fact {fmt(fact)}{RESET}")
            yield t
    for rule in ctx.rules:
        r = ctx.rename(rule)
        t = unify(r.head, g, theta)
        if t is None:
            continue  # only open rules whose head unifies with the goal
        body = " ∧ ".join(fmt(subst(p, t)) for p in r.body)
        ctx.log(depth, f"  {CYAN}→ {rule.id}{RESET}: {fmt(subst(r.head, t))} ← {body}")
        for t2 in bc_and(r.body, t, stack + [g], ctx, depth + 1):
            found = True
            yield t2
    if not found:
        ctx.log(depth, f"  {RED}✗ {fmt(g)} fails{RESET}")


def bc_and(goals, theta, stack, ctx, depth):
    """Prove a list of goals in order, threading the substitution through."""
    if not goals:
        yield theta
        return
    for t in bc_or(goals[0], theta, stack, ctx, depth):
        yield from bc_and(goals[1:], t, stack, ctx, depth)


def backward_chain(query, facts, rules):
    """Goal-driven inference: accept the FIRST proof of the query, add no facts.

    Returns (proved, trace_lines).
    """
    ctx = Ctx(facts, rules)
    proof = next(bc_or(query, {}, [], ctx, 0), None)
    return proof is not None, ctx.lines


# ------------------------------------------------------------------ output ---
def header(title):
    print(f"\n{BOLD}{CYAN}━━ {title} {'━' * max(3, 66 - len(title))}{RESET}")


def verdict(proved):
    return f"{GREEN}{BOLD}✓ PROVED{RESET}" if proved else f"{RED}{BOLD}✗ NOT PROVED{RESET}"


def show_kb(facts, rules):
    header("Knowledge base")
    print(f"  {BOLD}Facts{RESET}")
    for f in facts:
        print(f"    {fmt(f)}")
    print(f"  {BOLD}Rules{RESET} {DIM}(order matters){RESET}")
    for r in rules:
        print(f"    {r.id:<14} {' ∧ '.join(fmt(p) for p in r.body)}  ⇒  {fmt(r.head)}")


def show_forward(query, facts, rules):
    known, rounds = forward_chain(facts, rules)
    print(f"\n  {BOLD}Forward chaining{RESET}")
    for i, fired in enumerate(rounds, 1):
        if not fired:
            print(f"    {DIM}round {i}: nothing new → fixpoint{RESET}")
            continue
        print(f"    round {i}")
        for rule_id, theta, atom in fired:
            binding = ", ".join(f"{k}={v}" for k, v in theta.items())
            print(f"      {CYAN}{rule_id:<14}{RESET} {{{binding}}}  ⇒  {fmt(atom)}")
    new = [a for fired in rounds for _, _, a in fired]
    print(f"    new atoms, in order: {', '.join(fmt(a) for a in new) or '(none)'}")
    ans = answer_from_facts(query, known)
    print(f"    {verdict(ans is not None)}" + (f"  {DIM}{fmt(ans)}{RESET}" if ans else ""))
    return ans is not None


def show_backward(query, facts, rules):
    proved, lines = backward_chain(query, facts, rules)
    print(f"\n  {BOLD}Backward chaining{RESET}")
    for line in lines:
        print("    " + line)
    print(f"    {verdict(proved)}")
    return proved


def run(kb_path):
    facts, rules, queries = load_kb(kb_path)
    show_kb(facts, rules)

    summary = []
    for q in queries:
        header(f"Query: {fmt(q)}")
        fc = show_forward(q, facts, rules)
        bc = show_backward(q, facts, rules)
        summary.append((q, fc, bc))

    header("Summary")
    print(f"  {'query':<22} {'forward':<10} backward")
    for q, fc, bc in summary:
        mark = lambda ok: f"{GREEN}yes{RESET}" if ok else f"{RED}no{RESET}"
        pad = lambda ok: " " * (11 - (3 if ok else 2))
        print(f"  {fmt(q):<22} {mark(fc)}{pad(fc)}{mark(bc)}")

    # What-if experiment (report question 3).
    wq = parse_atom(WHAT_IF_QUERY)
    if wq in queries:
        header(f"What if we add {WHAT_IF_FACT}?")
        extra = facts + [parse_atom(WHAT_IF_FACT)]
        known, rounds = forward_chain(extra, rules)
        new = [a for fired in rounds for _, _, a in fired]
        print(f"  forward: new atoms, in order: {', '.join(fmt(a) for a in new)}")
        print(f"  forward : {fmt(wq)} {verdict(answer_from_facts(wq, known) is not None)}")
        print(f"  backward: {fmt(wq)} {verdict(backward_chain(wq, extra, rules)[0])}")
    print()


def main():
    ap = argparse.ArgumentParser(description="Forward/backward chaining on definite clauses")
    ap.add_argument("--kb", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "library.yaml"),
                    help="knowledge base YAML (default: library.yaml next to this script)")
    ap.add_argument("-o", "--output", metavar="FILE",
                    help="save the report to FILE as plain UTF-8 text (no colors)")
    args = ap.parse_args()

    if args.output:
        disable_colors()
        with open(args.output, "w", encoding="utf-8") as f, contextlib.redirect_stdout(f):
            run(args.kb)
        print(f"Report saved to {args.output}")
        return

    if not sys.stdout.isatty():  # e.g. `python chaining.py > file.txt`
        disable_colors()
    if hasattr(sys.stdout, "reconfigure"):  # avoid cp1252 garbling on Windows
        sys.stdout.reconfigure(encoding="utf-8")
    run(args.kb)


if __name__ == "__main__":
    main()
