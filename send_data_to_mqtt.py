import paho.mqtt.client as mqtt
import json
import time
from datetime import datetime

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "edge/demo/data"

client = mqtt.Client()

print("Connecting to MQTT broker...")
client.connect(BROKER, PORT, 60)

data = {
    "device_id": "edge-node-demo-01",
    "temperature": 28.5,
    "humidity": 62,
    "status": "normal",
    "timestamp": datetime.now().isoformat()
}

message = json.dumps(data)

client.publish(TOPIC, message)

print("Data sent to MQTT broker successfully")
print(message)

client.disconnect()