import json

class IndicatorCollector:
    def __init__(self):
        self.indicators = []

    # This method now takes a list of data directly instead of filenames
    def load_manual_data(self, data_list):
        self.indicators.extend(data_list)

    def find_repeated_indicators(self):
        seen = {}
        repeated = []
        
        # Check for duplicates based on the 'value' key
        for item in self.indicators:
            val = item.get('value')
            if val:
                seen[val] = seen.get(val, 0) + 1
        
        for val, count in seen.items():
            if count > 1:
                repeated.append(val)
                
        return repeated

collector = IndicatorCollector()
manual_data = [
    {"type": "IP", "value": "192.168.1.1", "note": "Gateway"},
    {"type": "IP", "value": "10.0.0.5", "note": "Database"},
    {"type": "IP", "value": "192.168.1.1", "note": "Duplicate Entry"},
    {"type": "File", "value": "shady_script.sh", "note": "Found in /tmp"}
]

# Load the text data 
collector.load_manual_data(manual_data)

#Process and find repeats
repeats = collector.find_repeated_indicators()

print("--- Scan Results ---")
print(f"Total indicators loaded: {len(collector.indicators)}")
print(f"Repeated indicators found: {repeats}")