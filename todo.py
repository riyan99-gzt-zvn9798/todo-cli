"""Simple command-line To-Do List Manager."""
import json
import sys

FILE = "tasks.json"
COMMANDS = {}


def load():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


# --- feature commands go below this line ---

def cmd_add(args):
    tasks = load()
    title = " ".join(args).strip()
    if not title:
        print("usage: todo.py add <title>")
        return 1
    tasks.append({"title": title, "done": False})
    save(tasks)
    print("Added:", title)


COMMANDS["add"] = cmd_add



def main(argv):
    if len(argv) < 2 or argv[1] not in COMMANDS:
        print("usage: todo.py <" + "|".join(COMMANDS) + "> [args]")
        return 1
    return COMMANDS[argv[1]](argv[2:]) or 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
