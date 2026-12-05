import os
import uuid
from rich.text import Text
from rich.table import Table
from rich.align import Align
from rich.console import Console
from prompt_toolkit import PromptSession
from prompt_toolkit import HTML


console = Console()
session = PromptSession()
session.app.output.bell = lambda: None

# show name in banner later
def center_print(color="white", string="\n"):
    col, _ = os.get_terminal_size()
    console.print(f"[{color}]{string.center(col)}[/{color}]")


def center_input(color="white", prompt="> "):
    col, _ = os.get_terminal_size()
    mid = int(col / 4)
    return session.prompt(HTML(f'<style fg="{color}">{" " * mid}{prompt}</style>'))


def center_table(table):
    col, _ = os.get_terminal_size()
    mid = int(col / 2)
    console.print(f"{" "*mid}{table}")


def banner(color="purple"):
    center_print(color, "███ ▀▓▒ █▀▓ ███▀▀▓▒ █▀▓ █▀▓")
    center_print(color, "░██ ██░ ███ ░██ ██░ ███ ███")
    center_print(color, "▒██ ░█░ ░██ ▒██▄▄▄▄ ░██ ░██")
    center_print(color, "▓▄▐ ▒▄■ ▒▄▓ ▓▄▐ ▒▄■ ▒▄▓ ▒▄▓")
    center_print(color, " ▀█▄▓▀  ▓██ ███▄▓█▄ ▓██ ▓██▄")


# replace data with actual numbers via socket pings
def dashboard():
    banner(color="purple")
    # connected hosts table
    status_table = Table(box=False)
    status_table.add_column(justify="center", header=Text("Agents alive:", style="bold"))
    # if 0 make red else style is green
    status_table.add_column(justify="center", header=Text("0", style="green"))
    status_table.add_row(Text("", style="purple", justify="center"))
    console.print(Align(status_table, "center"))

    # data table
    data_table = Table(box=False)
    data_table.add_column(justify="center")
    data_table.add_column(justify="center", header=Text("hostname", style="bold"))
    data_table.add_column(justify="center", header=Text("UUID", style="bold"))
    data_table.add_column(justify="center", header=Text("OS", style="bold"))
    data_table.add_column(justify="center", header=Text("IP", style="bold"))
    data_table.add_column(justify="center", header=Text("status", style="bold"))

    # add dummy data and make it dynamic later
    data_table.add_row("1.", "BlackBox", f"{str(uuid.uuid4())}" ,"Manjaro", "255.255.255.255", Text("online", style="green"))
    console.print(Align(data_table, "center"))


def cmd_clear():
    print("\033[2J\033[3J\033[H")
    dashboard()


# main function controls the order in which screens appear
def main():
    try:
        dashboard()
        while True:
            option = center_input()
            if option == "exit":
                exit(0)
            elif option == "clear":
                cmd_clear()
            elif option == "dashboard":
                dashboard()
            else:
                center_print(string=option)
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
