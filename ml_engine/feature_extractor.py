import time
import pandas as pd
import numpy as np
from collections import defaultdict

class FlowAggregator:
    def __init__(self, timeout=5.0):
        self.active_flows = {} # Key: (src_ip, dst_ip, src_port, dst_port, proto), Value: FlowData
        self.finished_flows = []
        self.timeout = timeout

    def process_packet(self, packet):
        if not packet.haslayer('IP'):
            return

        ip_layer = packet['IP']
        proto = ip_layer.proto
        src_ip = ip_layer.src
        dst_ip = ip_layer.dst
        
        src_port = 0
        dst_port = 0
        
        if packet.haslayer('TCP'):
            src_port = packet['TCP'].sport
            dst_port = packet['TCP'].dport
        elif packet.haslayer('UDP'):
            src_port = packet['UDP'].sport
            dst_port = packet['UDP'].dport

        # Flow Key (Bidirectional)
        key = tuple(sorted([(src_ip, src_port), (dst_ip, dst_port)])) + (proto,)
        
        current_time = time.time()

        if key not in self.active_flows:
            self.active_flows[key] = {
                'start_time': current_time,
                'last_seen': current_time,
                'src_ip': src_ip,
                'dst_ip': dst_ip,
                'src_port': src_port,
                'dst_port': dst_port,
                'protocol': proto,
                'total_packets': 0,
                'total_bytes': 0,
                'fwd_packets': 0,
                'bwd_packets': 0,
                'fwd_bytes': 0,
                'bwd_bytes': 0,
            }

        flow = self.active_flows[key]
        flow['last_seen'] = current_time
        flow['total_packets'] += 1
        flow['total_bytes'] += len(packet)

        # Directionality (Simplified)
        if src_ip == flow['src_ip']:
            flow['fwd_packets'] += 1
            flow['fwd_bytes'] += len(packet)
        else:
            flow['bwd_packets'] += 1
            flow['bwd_bytes'] += len(packet)

        # Check for timeouts
        self.check_timeouts(current_time)

    def check_timeouts(self, current_time):
        keys_to_remove = []
        for key, flow in self.active_flows.items():
            if current_time - flow['last_seen'] > self.timeout:
                # Flow finished
                flow['duration'] = (flow['last_seen'] - flow['start_time']) * 1000000 # Microseconds
                self.finished_flows.append(flow)
                keys_to_remove.append(key)
        
        for key in keys_to_remove:
            del self.active_flows[key]

    def get_finished_flows(self):
        flows = self.finished_flows
        self.finished_flows = []
        return flows

    def to_dataframe(self, flows):
        if not flows:
            return pd.DataFrame()
        
        data = []
        for f in flows:
            # Map to CICIDS2017 Feature Names (Best Effort)
            row = {
                'Destination Port': f['dst_port'],
                'Flow Duration': f['duration'],
                'Total Fwd Packets': f['fwd_packets'],
                'Total Backward Packets': f['bwd_packets'],
                'Total Length of Fwd Packets': f['fwd_bytes'],
                'Total Length of Bwd Packets': f['bwd_bytes'],
                'Protocol': f['protocol'],
                # Add other features as 0 or calculated if possible
                'Source IP': f['src_ip'], # Metadata, not for model
                'Destination IP': f['dst_ip'] # Metadata
            }
            data.append(row)
            
        return pd.DataFrame(data)
