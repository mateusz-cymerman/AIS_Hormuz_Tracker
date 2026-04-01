import tkinter as tk
from tkintermapview import TkinterMapView

class HormuzRadarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hormuz Radar - AIS Monitor")
        self.root.geometry("1000x700")

        self.ships = {}

        self.map_widget = TkinterMapView(self.root, width=1000, height=700, corner_radius=0)
        self.map_widget.set_tile_server("https://a.tile.openstreetmap.org/{z}/{x}/{y}.png")
        self.map_widget.pack(fill="both", expand=True)

        self.map_widget.set_position(26.1, 56.5)
        self.map_widget.set_zoom(8)

    def process_data(self, data):
        try:
            mmsi = str(data['MetaData'].get('MMSI'))
            msg_type = data.get('MessageType')

            if msg_type == "PositionReport":
                pos = data['Message']['PositionReport']
                lat, lon = pos['Latitude'], pos['Longitude']

                if lat == 0.0 and lon == 0.0:
                    return

                self.root.after(0, self.update_ship_marker, mmsi, lat, lon)

        except KeyError:
            pass

    def update_ship_marker(self, mmsi, lat, lon):
        existing_entry = self.ships.get(mmsi, {})
        label = existing_entry.get('name', f"MMSI:{mmsi}")

        if mmsi in self.ships and self.ships[mmsi]['marker'] is not None:
            self.ships[mmsi]['marker'].set_position(lat, lon)
        else:
            new_marker = self.map_widget.set_marker(
                lat, lon,
                text=label,
                marker_color_circle="red",
                marker_color_outside="darkred"
            )
            self.ships[mmsi] = {'marker': new_marker, 'name': label}


if __name__ == "__main__":
    root = tk.Tk()
    app = HormuzRadarApp(root)
    root.mainloop()