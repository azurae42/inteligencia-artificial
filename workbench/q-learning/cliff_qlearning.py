#!/usr/bin/env python3
"""Tarea 8 - Q-learning tabular en Cliff Walking (Sutton & Barto, 4x12).

Usage:
    python cliff_qlearning.py              # train, print results, save plot
    python cliff_qlearning.py --seed 7     # pick another seed
    python cliff_qlearning.py --show       # also open the plot window
    python cliff_qlearning.py -o out.txt   # save the report as plain text (no colors)

Environment rules (as in the book):
  * 4x12 grid, row 0 on top. S=(3,0), G=(3,11), cliff=(3,1)..(3,10).
  * Every step costs -1. Stepping on the cliff costs -100 and sends the
    agent back to S -- the episode CONTINUES.
  * Entering G ends the episode (reward -1). Walking into a wall = stay put.
"""
import argparse
import contextlib
import random
import sys

# ----------------------------------------------------------------- config --
ROWS, COLS = 4, 12
START, GOAL = (3, 0), (3, 11)
CLIFF = {(3, c) for c in range(1, 11)}

# Fixed action order = tie-break order (first one wins on ties).
ACTIONS = ["N", "E", "S", "W"]
DELTA = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
ARROW = {"N": "↑", "E": "→", "S": "↓", "W": "←"}

ALPHA, GAMMA, EPSILON = 0.5, 1.0, 0.1
EPISODES, MAX_STEPS = 500, 200

# ANSI colors (kept minimal)
BOLD, DIM, RESET = "\033[1m", "\033[2m", "\033[0m"
RED, GREEN, CYAN, YELLOW = "\033[31m", "\033[32m", "\033[36m", "\033[33m"


def disable_colors():
    """Blank out the ANSI codes so saved/redirected output is plain text."""
    global BOLD, DIM, RESET, RED, GREEN, CYAN, YELLOW
    BOLD = DIM = RESET = RED = GREEN = CYAN = YELLOW = ""


# ------------------------------------------------------------ environment --
def step(state, action):
    """Apply `action` in `state`.

    Returns (next_state, reward, done).
      - ordinary move (incl. bumping a wall or entering G): r = -1
      - cliff: r = -100, next state is START, done = False
      - entering G: done = True
    """
    dr, dc = DELTA[action]
    r, c = state[0] + dr, state[1] + dc
    if not (0 <= r < ROWS and 0 <= c < COLS):  # off the map -> stay
        r, c = state
    nxt = (r, c)
    if nxt in CLIFF:
        return START, -100, False
    return nxt, -1, nxt == GOAL


# -------------------------------------------------------------- Q-learning --
def empty_q():
    """Q table: one list of 4 values (one per action) for each non-terminal
    cell, all initialised to 0."""
    return {(r, c): [0.0] * len(ACTIONS)
            for r in range(ROWS) for c in range(COLS)
            if (r, c) != GOAL and (r, c) not in CLIFF}


def argmax_action(q_row):
    """Index of the best action; ties go to the first one in ACTIONS order."""
    best = 0
    for i, v in enumerate(q_row):
        if v > q_row[best]:
            best = i
    return best


def epsilon_greedy(Q, state, epsilon, rng):
    """With prob. epsilon pick a random action, otherwise the greedy one."""
    if rng.random() < epsilon:
        return rng.randrange(len(ACTIONS))
    return argmax_action(Q[state])


def q_update(Q, s, a, r, s_next, done):
    """One Q-learning backup:

        Q(s,a) <- Q(s,a) + alpha * [ r + gamma * max_a' Q(s',a') - Q(s,a) ]

    The target uses the MAX over next actions (off-policy), not the action
    the agent will actually take next. If s' is terminal (the goal) the
    future value is 0. Note that after falling off the cliff, s' = START,
    which is a normal state, so max_a' Q(START, a') is used.
    """
    future = 0.0 if done else max(Q[s_next])
    target = r + GAMMA * future
    Q[s][a] += ALPHA * (target - Q[s][a])


def train(seed):
    """Run Q-learning for EPISODES episodes with epsilon-greedy behaviour.

    Returns (Q, rewards) where rewards[i] is the total (undiscounted)
    reward of training episode i, exploration included.
    """
    rng = random.Random(seed)
    Q = empty_q()
    rewards = []
    for _ in range(EPISODES):
        s, total = START, 0
        for _ in range(MAX_STEPS):
            a = epsilon_greedy(Q, s, EPSILON, rng)
            s_next, r, done = step(s, ACTIONS[a])
            q_update(Q, s, a, r, s_next, done)
            total += r
            s = s_next
            if done:
                break
        rewards.append(total)
    return Q, rewards


def greedy_rollout(Q):
    """Follow the greedy policy (epsilon = 0) from START.

    Returns (path, actions, total_return, reached_goal).
    """
    s, path, acts, total = START, [START], [], 0
    for _ in range(MAX_STEPS):
        a = ACTIONS[argmax_action(Q[s])]
        s, r, done = step(s, a)
        path.append(s)
        acts.append(a)
        total += r
        if done:
            return path, acts, total, True
    return path, acts, total, False


# ------------------------------------------------------------------ output --
def moving_average(xs, w=10):
    """Trailing moving average (shorter window at the start)."""
    out = []
    for i in range(len(xs)):
        chunk = xs[max(0, i - w + 1): i + 1]
        out.append(sum(chunk) / len(chunk))
    return out


def print_policy(Q, path):
    """Draw the greedy policy as arrows; cells on the greedy path are green."""
    on_path = set(path)
    print(f"{BOLD}Greedy policy{RESET}  {DIM}(green = path followed from S){RESET}\n")
    print("      " + " ".join(f"{c:>2}" for c in range(COLS)))
    for r in range(ROWS):
        cells = []
        for c in range(COLS):
            pos = (r, c)
            if pos == START:
                cells.append(f"{YELLOW}{BOLD} S{RESET}")
            elif pos == GOAL:
                cells.append(f"{YELLOW}{BOLD} G{RESET}")
            elif pos in CLIFF:
                cells.append(f"{RED} ▓{RESET}")
            else:
                arrow = ARROW[ACTIONS[argmax_action(Q[pos])]]
                color = GREEN + BOLD if pos in on_path else DIM
                cells.append(f"{color} {arrow}{RESET}")
        print(f"  {r:>2}  " + " ".join(cells))
    print()


def plot_rewards(rewards, path, show):
    """Save (and optionally show) the per-episode training reward curve."""
    import matplotlib
    if not show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(rewards, color="tab:blue", alpha=0.25, linewidth=0.8, label="per episode")
    ax.plot(moving_average(rewards), color="tab:blue", linewidth=2,
            label="moving average (10)")
    ax.axhline(-13, color="gray", linestyle="--", linewidth=1, label="optimal (-13)")
    ax.set_ylim(-150, 0)
    ax.set_xlabel("Episodes")
    ax.set_ylabel("Sum of rewards during episode")
    ax.set_title(f"Q-learning on Cliff Walking (α={ALPHA}, ε={EPSILON})")
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    if show:
        plt.show()


def run(args):
    """Train, evaluate and print the whole report to stdout."""
    print(f"\n{BOLD}{CYAN}Q-learning · Cliff Walking 4x12{RESET}")
    print(f"{DIM}α={ALPHA}  γ={GAMMA}  ε={EPSILON}  episodes={EPISODES}  "
          f"max_steps={MAX_STEPS}  seed={args.seed}{RESET}")
    print(f"{DIM}tie-break order: {' > '.join(ACTIONS)}{RESET}\n")

    # Sanity checks from the assignment (step 3).
    assert step(START, "N") == ((2, 0), -1, False)
    assert step(START, "E") == (START, -100, False)
    assert step((2, 11), "S") == (GOAL, -1, True)

    Q, rewards = train(args.seed)
    path, acts, ret, ok = greedy_rollout(Q)

    print_policy(Q, path)

    print(f"{BOLD}Greedy evaluation (ε = 0){RESET}")
    print(f"  actions : {' '.join(acts)}")
    print(f"  steps   : {len(acts)}")
    color = GREEN if ok and ret == -13 else RED
    print(f"  return  : {color}{BOLD}{ret}{RESET}"
          f"{'' if ok else '  (never reached G!)'}")
    print(f"  optimal : {'yes ✓' if ok and ret == -13 else 'no ✗'}\n")

    ma = moving_average(rewards)
    print(f"{BOLD}Training rewards{RESET}  {DIM}(ε-greedy on){RESET}")
    print(f"  first 10 episodes avg : {sum(rewards[:10]) / 10:8.1f}")
    print(f"  last 100 episodes avg : {sum(rewards[-100:]) / 100:8.1f}")
    print(f"  final moving avg (10) : {ma[-1]:8.1f}")
    print(f"  best / worst episode  : {max(rewards)} / {min(rewards)}\n")

    plot_rewards(rewards, args.plot, args.show)
    print(f"{DIM}plot saved to {args.plot}{RESET}\n")


def main():
    ap = argparse.ArgumentParser(description="Q-learning on Cliff Walking")
    ap.add_argument("--seed", type=int, default=42, help="RNG seed (default 42)")
    ap.add_argument("--plot", default="rewards.png", help="output plot file")
    ap.add_argument("--show", action="store_true", help="open the plot window")
    ap.add_argument("-o", "--output", metavar="FILE",
                    help="save the report to FILE as plain UTF-8 text (no colors)")
    args = ap.parse_args()

    if args.output:
        disable_colors()
        with open(args.output, "w", encoding="utf-8") as f, contextlib.redirect_stdout(f):
            run(args)
        print(f"Report saved to {args.output}")
        return

    if not sys.stdout.isatty():  # e.g. `python script.py > file.txt`
        disable_colors()
    if hasattr(sys.stdout, "reconfigure"):  # avoid cp1252 garbling on Windows
        sys.stdout.reconfigure(encoding="utf-8")
    run(args)


if __name__ == "__main__":
    main()