<p align="center">
  <img src="https://github.com/Jdigitalz/Vigil/blob/main/images/Vigil_banner.png?raw=true" alt="Vigil Banner">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Made%20with-Java-ED8B00?logo=openjdk&logoColor=white">
</p>

<p align="center">🛠️ Active Development! 🛠️</p>

---

this project is a simple system administration tool created with python and java. Vigil has the ability to monitor system resources, send commands via tcp tunnel and view the screen of the connected agents. 

---
### Development Notice 📣
I wanted to take a moment and apologize for the very slow development of Vigil. Many design choices are changing within Vigil (like changing the agent from Python to C), and they are taking longer than expected for development.

Thank you for your patience.

**Development has not been abandoned.**

---
## Installation
`Add installation commands here`


# Vigil Command Reference

## Dashboard Commands

### Agent Discovery

| Command | Arguments | Description |
|---|---|---|
| `ping` | `DEVICE_NAME` or `IP_ADDRESS` | Checks whether a specific agent is online and responding. |
| `ping` | `-all` | Checks the availability of all registered agents. |

### System Monitoring

| Command | Arguments | Description |
|---|---|---|
| `stat` | `DEVICE_NAME` or `IP_ADDRESS` | Displays all available resource statistics (CPU, GPU, and RAM) for the selected agent. |
| `stat` | `DEVICE_NAME` or `IP_ADDRESS` `-cpu` | Displays CPU utilization for the selected agent. |
| `stat` | `DEVICE_NAME` or `IP_ADDRESS` `-gpu` | Displays GPU utilization for the selected agent. |
| `stat` | `DEVICE_NAME` or `IP_ADDRESS` `-ram` | Displays RAM utilization for the selected agent. |
| `stat` | `-all` | Displays all resource statistics for every online agent. |

### Process Management

| Command | Arguments | Description |
|---|---|---|
| `procview` | `DEVICE_NAME` or `IP_ADDRESS` | Displays all currently running processes on the selected agent. |
| `procview` | `DEVICE_NAME` or `IP_ADDRESS` `-n PROCESS_NAME` | Filters the process list by the specified process name. |
| `procview` | `DEVICE_NAME` or `IP_ADDRESS` `-l NUMBER` | Limits the number of displayed processes to the specified amount. |

**Note:** The `-n` and `-l` arguments cannot be combined.

### Agent Management

| Command | Arguments | Description |
|---|---|---|
| `remove_agent` | `DEVICE_NAME` or `IP_ADDRESS` | Removes the specified agent from the Vigil dashboard. |

### Remote Access

| Command | Arguments | Description |
|---|---|---|
| `start_shell` | `DEVICE_NAME` or `IP_ADDRESS` | Requests confirmation from the host to establish a TCP shell session. Monitoring and process inspection commands are also available during the session. |
| `share_screen` | `DEVICE_NAME` or `IP_ADDRESS` | Opens a separate window to view the connected agent's screen. Screen sharing is read-only. |

## Agent Commands (TCP Connected)

The following commands are available after establishing a TCP shell connection with an agent.

### Power Management

| Command | Arguments | Description |
|---|---|---|
| `power` | `shutdown` | Shuts down the agent's host machine. |
| `power` | `restart` | Restarts the agent's host machine. |
| `power` | `sleep` | Puts the agent's host machine into sleep mode. |

---

# 🔮 Future developments 🔮
- GUI version of vigil
- More monitoring based commands
- Make windows version of Vigil
