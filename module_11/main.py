from shlex import split
from commands.help import help_command
from commands.tasks import make_task
from helpers.args import parse_add

def main():
    print("Task manager. Press help for help.")
    while True:
        try:
            raw = input("> ").strip()
            parts = split(raw)
            cmd, args = parts[0], parts[1:]
            match cmd:
                case "help":
                    help_command()
                case "add":
                    title, prio, due, tags = parse_add(args)
                    print(make_task(2, title, due=due, prio=prio, tags=tags))
                case "remove":
                    pass
                case "edit":
                    pass
                case "tags":
                    pass
                case "exit":
                    break
                case _:
                    print("Invalid command")
        except KeyboardInterrupt:
            print("\nBye!")
            break
        except Exception as e:
            print(f'ERROR: {e}')

if __name__ == "__main__":
    print(make_task(1, "записать лекцию"))
    main()
