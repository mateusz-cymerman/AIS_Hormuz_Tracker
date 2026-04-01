# AIS Hormuz Tracker

![Map after an hour of collecting data 01.04.2026](HormuzRadar.png)

## Libraries to install
* **`websockets`** 
* **`tkintermapview`**

## Workflow: Data -> Save -> Visualize

### Data (connector.py)
I decided to gather data from *aisstream.io* due to its high quality and the fact that it is free to use. To connect to the stream, as described in the *aisstream.io* documentation, I used an asynchronous "with" syntax with the websockets library. This allows for a stable TCP connection via *wss://stream.aisstream.io/v0/stream*.

**[01.04.2026] Update:**
Due to massive bot spams that were mentioned in Github Issues for *aisstream.io*, collecting data is almost impossible, the socket is not receiving any data.

### Save
The run_and_save.py is responsible for saving the incoming data and sending it to the visualizer (**gui_monitor.py**)

### Visualize
The gui_monitor.py gathers data from run_and_save.py and presents it on a simple tkinter map

To ensure accuracy, we can compare these results with satellite imagery from Sentinel Hub. This helps in finding anomalies, such as:
* Shadow ships.
* GPS spoofing attempts.
* Potential data errors from aisstream.io.


