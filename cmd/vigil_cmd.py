import os
import uuid
import shlex
from rich.text import Text
from rich.table import Table
from rich.align import Align
from rich.status import Status
from rich.console import Console
from prompt_toolkit import PromptSession
from prompt_toolkit import HTML

# vigil networking functions
from vigil_net import awake_sweep


console = Console()
session = PromptSession()
session.app.output.bell = lambda: None


class agent:
    def __init__(self, hostname, uuid, ip, os):
        self.hostname = hostname
        self.uuid = uuid
        self.ip = ip
        self.os = os
        self.status = None

    def get_hostname(self):
        return self.hostname

    def get_uuid(self):
        return self.uuid

    def get_ip(self):
        return self.ip

    def get_os(self):
        return self.os

    def get_status(self):
        return self.status

    def set_status(self, data):
        self.status = data


def agent_reader():
    agent_list = []
    with open("saved_agents.data", "r") as file:
        while line := file.readline():
            agent_data = shlex.split(line)
            agent_list.append(agent(hostname=agent_data[0],
                                    uuid=agent_data[1],
                                    os=agent_data[2],
                                    ip=agent_data[3]))
        return agent_list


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
def dashboard(agent_list, amount_alive):
    banner(color="purple")
    # connected hosts table
    status_table = Table(box=False)
    status_table.add_column(justify="center", header=Text("Agents alive:", style="bold"))
    # if 0 make red else style is green
    status_table.add_column(justify="center", header=amount_alive)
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
    agent_count = 1
    for agent in agent_list:
        data_table.add_row(str(agent_count)+".",
                           agent.get_hostname(),
                           agent.get_uuid(),
                           agent.get_os(),
                           agent.get_ip(),
                           agent.get_status())
        agent_count += 1
    console.print(Align(data_table, "center"))


def cmd_clear(agents_list, amount_alive):
    print("\033[2J\033[3J\033[H")
    dashboard(agents_list, amount_alive)


# main function controls the order in which screens appear
def main():
    status = Status(Text("Checking Hosts...", style="purple"),
                    spinner="dots",
                    spinner_style="purple",
                    console=console)
    status.start()
    agents_list = agent_reader()
    amount = awake_sweep(agents_list)
    try:
        status.stop()
        dashboard(agents_list, amount)
        while True:
            option = center_input()
            if option == "exit":
                exit(0)
            elif option == "clear":
                cmd_clear(agents_list, amount)
            else:
                center_print(string=option)
    except KeyboardInterrupt:
        return


if __name__ == "__main__":
    main()
