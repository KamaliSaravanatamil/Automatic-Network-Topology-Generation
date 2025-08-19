
# import os
# import re
# import networkx as nx
# import matplotlib.pyplot as plt

# # Step 1: Parse router config files to extract info
# def parse_config(file_path):
#     router_id = None
#     interfaces = {}
#     current_interface = None
#     with open(file_path, 'r') as f:
#         for line in f:
#             line = line.strip()
#             if line.startswith('hostname'):
#                 router_id = line.split()[1].strip()
#             elif line.startswith('interface'):
#                 current_interface = line.split()[1].strip()
#                 interfaces[current_interface] = {'ip': None, 'bandwidth': None}
#             elif current_interface and 'ip address' in line:
#                 parts = line.split()
#                 if len(parts) >= 3:
#                     interfaces[current_interface]['ip'] = parts[2]
#             elif current_interface and 'bandwidth' in line:
#                 parts = line.split()
#                 if len(parts) >= 2 and parts[1].isdigit():
#                     interfaces[current_interface]['bandwidth'] = int(parts[1])
#     return router_id, interfaces
    

# # Step 2: Build topology graph from parsed data
# def build_topology(config_dir):
#     G = nx.Graph()
#     router_interfaces = {}

#     for filename in os.listdir(config_dir):
#         if filename.endswith('.dump'):
#             file_path = os.path.join(config_dir, filename)
#             router_id, interfaces = parse_config(file_path)
#             if not router_id:
#                 print(f"Skipping file {filename} - hostname not found")
#                 continue  # skip files without hostname
#             router_interfaces[router_id] = interfaces
#             G.add_node(router_id, type='router')


#     # Naive example: connect routers if their interfaces share IP subnet (simplified)
#     routers = list(router_interfaces.keys())
#     for i in range(len(routers)):
#         for j in range(i+1, len(routers)):
#             r1 = routers[i]
#             r2 = routers[j]
#             for intf1, data1 in router_interfaces[r1].items():
#                 for intf2, data2 in router_interfaces[r2].items():
#                     if data1['ip'] and data2['ip']:
#                         # Check same network (assume /24 mask)
#                         if data1['ip'].rsplit('.',1)[0] == data2['ip'].rsplit('.',1):
#                             bw = min(
#                                 data1['bandwidth'] if data1['bandwidth'] else 1000,
#                                 data2['bandwidth'] if data2['bandwidth'] else 1000)
#                             G.add_edge(r1, r2, bandwidth=bw)
#     return G,router_interfaces

 
# # def analyze_bandwidth(G, threshold=100):
# #     issues = []
# #     for u, v, data in G.edges(data=True):
# #         bw = data.get('bandwidth', 1000)
# #         if bw < threshold:
# #             issues.append(f'Link {u} - {v} bandwidth {bw}Mbps below threshold {threshold}Mbps')
# #     return issues

# # # Step 4: Visualize topology
# # def visualize_topology(G):
# #     pos = nx.spring_layout(G)
# #     labels = {n: n for n in G.nodes()}
# #     edge_labels = {(u, v): f"{data.get('bandwidth', 'NA')}Mbps" for u, v, data in G.edges(data=True)}
# #     nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000)
# #     nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
# #     plt.show()
# import threading
# import queue
# import time

# class Router(threading.Thread):
#     def __init__(self, router_id):
#         super().__init__()
#         self.router_id = router_id
#         self.inbox = queue.Queue()
#         self.neighbors = []  # list of Router objects for direct communication
#         self.running = True
#         self.paused = threading.Event()
#         self.paused.set()  # Start unpaused
#         self.log = []

#     def run(self):
#         while self.running:
#             self.paused.wait()
#             try:
#                 msg = self.inbox.get(timeout=1)
#                 self.process_message(msg)
#             except queue.Empty:
#                 pass
#             # Periodic tasks or simulated routing updates here
#             time.sleep(0.1)

#     def process_message(self, msg):
#         self.log.append(f"Received: {msg}")
#         print(f"{self.router_id} got message: {msg}")

#     def send_message(self, msg, neighbor_id):
#         for neighbor in self.neighbors:
#             if neighbor.router_id == neighbor_id:
#                 neighbor.inbox.put(f"From {self.router_id}: {msg}")

#     def pause(self):
#         self.paused.clear()

#     def resume(self):
#         self.paused.set()

#     def stop(self):
#         self.running = False
#         self.resume()

# def create_router_threads(G):
#     routers = {}
#     for node in G.nodes:
#         router = Router(node)
#         routers[node] = router

#     # Set neighbors based on graph edges
#     for u, v in G.edges:
#         routers[u].neighbors.append(routers[v])
#         routers[v].neighbors.append(routers[u])

#     return routers


# def start_simulation(routers):
#     for r in routers.values():
#         r.start()

# def stop_simulation(routers):
#     for r in routers.values():
#         r.stop()
#     for r in routers.values():
#         r.join()

# def pause_simulation(routers):
#     for r in routers.values():
#         r.pause()

# def resume_simulation(routers):
#     for r in routers.values():
#         r.resume()
# if __name__ == '__main__':
#     config_dir = 'Conf'  # folder with .dump config files
#     G, router_data = build_topology(config_dir)
#     routers = create_router_threads(G)

#     start_simulation(routers)

#     # Example: Send message from R1 to neighbors
#     routers['R1'].send_message("Hello neighbors!", 'R2')

#     time.sleep(5)  # Let threads run

#     pause_simulation(routers)
#     print("Simulation paused")

#     time.sleep(3)

#     resume_simulation(routers)
#     print("Simulation resumed")

#     time.sleep(5)

#     stop_simulation(routers)
#     print("Simulation stopped")



# # # Example Usage
# # config_directory = 'Conf'  # Folder containing R1.dump, R2.dump, etc.
# # topology_graph = build_topology(config_directory)
# # issues_found = analyze_bandwidth(topology_graph)
# # visualize_topology(topology_graph)

# # print("Bandwidth Issues:")
# # for issue in issues_found:
# #     print(issue)



# import os
# import re
# import networkx as nx
# import matplotlib.pyplot as plt
# import threading
# import queue
# import time

# # Step 1: Parse router config files to extract info
# def parse_config(file_path):
#     router_id = None
#     interfaces = {}
#     current_interface = None
#     with open(file_path, 'r') as f:
#         for line in f:
#             line = line.strip()
#             if line.startswith('hostname'):
#                 router_id = line.split()[1].strip()
#             elif line.startswith('interface'):
#                 current_interface = line.split()[1].strip()
#                 interfaces[current_interface] = {'ip': None, 'bandwidth': None}
#             elif current_interface and 'ip address' in line:
#                 parts = line.split()
#                 if len(parts) >= 3:
#                     interfaces[current_interface]['ip'] = parts[2]
#             elif current_interface and 'bandwidth' in line:
#                 parts = line.split()
#                 if len(parts) >= 2 and parts[1].isdigit():
#                     interfaces[current_interface]['bandwidth'] = int(parts[1])
#     return router_id, interfaces

# # Step 2: Build topology graph from parsed data
# def build_topology(config_dir):
#     G = nx.Graph()
#     router_interfaces = {}

#     for filename in os.listdir(config_dir):
#         if filename.endswith('.dump'):
#             file_path = os.path.join(config_dir, filename)
#             router_id, interfaces = parse_config(file_path)
#             if not router_id:
#                 print(f"Skipping file {filename} - hostname not found")
#                 continue
#             router_interfaces[router_id] = interfaces
#             G.add_node(router_id, type='router')

#     # Connect routers if interfaces share same /24 subnet (simplified)
#     routers = list(router_interfaces.keys())
#     for i in range(len(routers)):
#         for j in range(i+1, len(routers)):
#             r1 = routers[i]
#             r2 = routers[j]
#             for intf1, data1 in router_interfaces[r1].items():
#                 for intf2, data2 in router_interfaces[r2].items():
#                     if data1['ip'] and data2['ip']:
#                         # Check network by ignoring last octet
#                         if data1['ip'].rsplit('.',1) == data2['ip'].rsplit('.',1):

#                             bw = min(
#                                 data1['bandwidth'] if data1['bandwidth'] else 1000,
#                                 data2['bandwidth'] if data2['bandwidth'] else 1000)
#                             G.add_edge(r1, r2, bandwidth=bw)
#     return G, router_interfaces

# def analyze_bandwidth(G, threshold=100):
#     issues = []
#     for u, v, data in G.edges(data=True):
#         bw = data.get('bandwidth', 1000)
#         if bw < threshold:
#             issues.append(f'Link {u} - {v} bandwidth {bw}Mbps below threshold {threshold}Mbps')
#     return issues

# def visualize_topology(G):
#     pos = nx.spring_layout(G)
#     labels = {n: n for n in G.nodes()}
#     edge_labels = {(u, v): f"{data.get('bandwidth', 'NA')}Mbps" for u, v, data in G.edges(data=True)}
#     nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000)
#     nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
#     plt.show()

# class Router(threading.Thread):
#     def __init__(self, router_id):
#         super().__init__()
#         self.router_id = router_id
#         self.inbox = queue.Queue()
#         self.neighbors = []  # list of Router objects for direct communication
#         self.running = True
#         self.paused = threading.Event()
#         self.paused.set()  # Start unpaused
#         self.log = []

#     def run(self):
#         while self.running:
#             self.paused.wait()
#             try:
#                 msg = self.inbox.get(timeout=1)
#                 self.process_message(msg)
#             except queue.Empty:
#                 pass
#             # Periodic tasks or simulated routing updates here
#             time.sleep(0.1)

#     def process_message(self, msg):
#         self.log.append(f"Received: {msg}")
#         print(f"{self.router_id} got message: {msg}")

#     def send_message(self, msg, neighbor_id):
#         for neighbor in self.neighbors:
#             if neighbor.router_id == neighbor_id:
#                 neighbor.inbox.put(f"From {self.router_id}: {msg}")

#     def pause(self):
#         self.paused.clear()

#     def resume(self):
#         self.paused.set()

#     def stop(self):
#         self.running = False
#         self.resume()

# def create_router_threads(G):
#     routers = {}
#     for node in G.nodes:
#         router = Router(node)
#         routers[node] = router

#     # Set neighbors based on graph edges
#     for u, v in G.edges:
#         routers[u].neighbors.append(routers[v])
#         routers[v].neighbors.append(routers[u])

#     return routers

# def start_simulation(routers):
#     for r in routers.values():
#         r.start()

# def stop_simulation(routers):
#     for r in routers.values():
#         r.stop()
#     for r in routers.values():
#         r.join()

# def pause_simulation(routers):
#     for r in routers.values():
#         r.pause()

# def resume_simulation(routers):
#     for r in routers.values():
#         r.resume()

# if __name__ == '__main__':
#     config_dir = 'Conf'  # folder with .dump config files
#     G, router_data = build_topology(config_dir)

#     # Visualize the topology
#     visualize_topology(G)

#     # Analyze bandwidth
#     issues = analyze_bandwidth(G)
#     if issues:
#         print("Bandwidth Issues:")
#         for issue in issues:
#             print(issue)
#     else:
#         print("No bandwidth issues detected.")

#     routers = create_router_threads(G)
#     start_simulation(routers)

#     # Example: Send message from R1 to neighbors
#     if 'R1' in routers and 'R2' in routers:
#         routers['R1'].send_message("Hello neighbors!", 'R2')

#     time.sleep(5)  # Let threads run

#     pause_simulation(routers)
#     print("Simulation paused")

#     time.sleep(3)

#     resume_simulation(routers)
#     print("Simulation resumed")

#     time.sleep(5)

#     stop_simulation(routers)
#     print("Simulation stopped")



import os
import networkx as nx
import matplotlib.pyplot as plt
import threading
import queue
import time

# Parser for router/switch configs
def parse_config(file_path):
    device_id = None
    device_type = 'router'  # Default type
    interfaces = {}
    current_interface = None
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('hostname'):
                device_id = line.split()[1].strip()
            elif line.startswith('interface'):
                current_interface = line.split()[1].strip()
                interfaces[current_interface] = {'ip': None, 'bandwidth': None}
            elif current_interface and 'ip address' in line:
                parts = line.split()
                if len(parts) >= 3:
                    interfaces[current_interface]['ip'] = parts[2]  # Corrected to assign IP string
            elif current_interface and 'bandwidth' in line:
                parts = line.split()
                if len(parts) >= 2 and parts[1].isdigit():
                    interfaces[current_interface]['bandwidth'] = int(parts[1])
            elif line.startswith('device_type'):
                device_type = line.split()[1].strip()
    return device_id, device_type, interfaces

# Build topology graph
def build_topology(config_dir):
    G = nx.Graph()
    device_interfaces = {}

    for filename in os.listdir(config_dir):
        if filename.endswith('.dump'):
            file_path = os.path.join(config_dir, filename)
            device_id, device_type, interfaces = parse_config(file_path)
            if not device_id:
                print(f"Skipping file {filename} - hostname not found")
                continue
            device_interfaces[device_id] = interfaces
            G.add_node(device_id, type=device_type)

    devices = list(device_interfaces.keys())
    for i in range(len(devices)):
        for j in range(i + 1, len(devices)):
            d1 = devices[i]
            d2 = devices[j]
            for intf1, data1 in device_interfaces[d1].items():
                for intf2, data2 in device_interfaces[d2].items():
                    if data1['ip'] and data2['ip']:
                        # Corrected subnet comparison with [0]
                        if data1['ip'].rsplit('.', 1) == data2['ip'].rsplit('.', 1):
                            bw = min(
                                data1['bandwidth'] if data1['bandwidth'] else 1000,
                                data2['bandwidth'] if data2['bandwidth'] else 1000)
                            G.add_edge(d1, d2, bandwidth=bw)
    return G, device_interfaces

# Analyze bandwidth on edges
def analyze_bandwidth(G, threshold=100):
    issues = []
    for u, v, data in G.edges(data=True):
        bw = data.get('bandwidth', 1000)
        if bw < threshold:
            issues.append(f'Link {u} - {v} bandwidth {bw}Mbps below threshold {threshold}Mbps')
    return issues

# Visualize network topology graph
def visualize_topology(G):
    pos = nx.spring_layout(G)
    edge_labels = {(u, v): f"{data.get('bandwidth', 'NA')}Mbps" for u, v, data in G.edges(data=True)}
    node_colors = ['lightblue' if G.nodes[n]['type']=='router' else 'orange' for n in G]
    nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=2200, font_weight='bold')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Network Topology")
    plt.show()

# Thread class for simulating each device
class DeviceThread(threading.Thread):
    def __init__(self, device_id, device_type):
        super().__init__()
        self.device_id = device_id
        self.device_type = device_type
        self.inbox = queue.Queue()
        self.neighbors = []
        self.running = threading.Event()
        self.running.set()
        self.paused = threading.Event()
        self.paused.set()
        self.stats = {
            'messages_received': 0,
            'messages_sent': 0,
            'errors': 0
        }
        self.log = []

    def run(self):
        while self.running.is_set():
            self.paused.wait()  # Block if paused
            try:
                msg = self.inbox.get(timeout=0.5)
                self.process_message(msg)
            except queue.Empty:
                pass
            time.sleep(0.1)

    def process_message(self, msg):
        self.stats['messages_received'] += 1
        self.log.append(f"Received: {msg}")
        print(f"{self.device_id} ({self.device_type}) got message: {msg}")

    def send_message(self, msg, neighbor_id):
        neighbor = next((n for n in self.neighbors if n.device_id == neighbor_id), None)
        if neighbor:
            neighbor.inbox.put(f"From {self.device_id}: {msg}")
            self.stats['messages_sent'] += 1

    def pause(self):
        self.paused.clear()

    def resume(self):
        self.paused.set()

    def stop(self):
        self.running.clear()
        self.resume()

# Create threads for all devices and assign neighbors
def create_device_threads(G):
    threads = {}
    for node in G.nodes:
        device_type = G.nodes[node].get('type', 'router')
        t = DeviceThread(node, device_type)
        threads[node] = t

    for u, v in G.edges:
        threads[u].neighbors.append(threads[v])
        threads[v].neighbors.append(threads[u])

    return threads

def start_simulation(threads):
    for t in threads.values():
        t.start()

def pause_simulation(threads):
    for t in threads.values():
        t.pause()

def resume_simulation(threads):
    for t in threads.values():
        t.resume()

def stop_simulation(threads):
    for t in threads.values():
        t.stop()
    for t in threads.values():
        t.join()

# Main program execution
if __name__ == '__main__':
    config_dir = 'Conf'  # Ensure your .dump files are located here

    G, device_interfaces = build_topology(config_dir)
    visualize_topology(G)

    issues = analyze_bandwidth(G)
    if issues:
        print("Bandwidth Issues:")
        for issue in issues:
            print(issue)
    else:
        print("No bandwidth issues detected.")

    device_threads = create_device_threads(G)
    start_simulation(device_threads)

    # Example: Send messages from R1 to neighbors if R1 exists
    if 'R1' in device_threads:
        for neighbor in device_threads['R1'].neighbors:
            device_threads['R1'].send_message("Hello neighbor!", neighbor.device_id)

    time.sleep(5)

    pause_simulation(device_threads)
    print("Simulation paused.")

    time.sleep(3)

    resume_simulation(device_threads)
    print("Simulation resumed.")

    time.sleep(5)

    stop_simulation(device_threads)
    print("Simulation stopped.")
