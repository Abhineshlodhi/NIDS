from django.core.management.base import BaseCommand
from scapy.all import sniff
from ml_engine.feature_extractor import FlowAggregator
from ml_engine.predictor import NIDSPredictor
from detection.models import DetectionResult, AlertLog
from django.utils import timezone
import time
import threading

class Command(BaseCommand):
    help = 'Starts the real-time packet sniffer'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting NIDS Sniffer... Press Ctrl+C to stop.'))
        
        self.aggregator = FlowAggregator(timeout=2.0) # 2 seconds timeout for demo
        self.predictor = NIDSPredictor() # Load default model
        
        # Start a separate thread to check for timeouts periodically
        self.running = True
        timeout_thread = threading.Thread(target=self.check_timeouts_loop)
        timeout_thread.daemon = True
        timeout_thread.start()

        try:
            # Sniff packets (store=0 to avoid memory issues)
            sniff(prn=self.process_packet, store=0)
        except KeyboardInterrupt:
            self.running = False
            self.stdout.write(self.style.SUCCESS('\nStopping Sniffer...'))

    def process_packet(self, packet):
        self.aggregator.process_packet(packet)

    def check_timeouts_loop(self):
        while self.running:
            time.sleep(1.0)
            # Process finished flows
            finished_flows = self.aggregator.get_finished_flows()
            if finished_flows:
                self.analyze_flows(finished_flows)
            
            # Force check timeouts on active flows
            self.aggregator.check_timeouts(time.time())

    def analyze_flows(self, flows):
        df = self.aggregator.to_dataframe(flows)
        if df.empty:
            return

        predictions = self.predictor.predict(df)
        
        results_to_create = []
        alerts_to_create = []

        for i, (label, conf) in enumerate(predictions):
            flow = flows[i]
            is_malicious = (label == 'ATTACK')
            
            # Create DetectionResult
            results_to_create.append(DetectionResult(
                source_ip=flow['src_ip'],
                destination_ip=flow['dst_ip'],
                protocol=str(flow['protocol']),
                prediction=label,
                confidence=conf,
                is_malicious=is_malicious
            ))

            # Create Alert if malicious
            if is_malicious:
                alerts_to_create.append(AlertLog(
                    severity='high',
                    message=f"Detected {label} attack from {flow['src_ip']} to {flow['dst_ip']}",
                    source_ip=flow['src_ip'],
                    attack_type=label
                ))
                self.stdout.write(self.style.WARNING(f"[ALERT] {label} detected from {flow['src_ip']}"))

        # Bulk save
        if results_to_create:
            DetectionResult.objects.bulk_create(results_to_create)
        if alerts_to_create:
            AlertLog.objects.bulk_create(alerts_to_create)
