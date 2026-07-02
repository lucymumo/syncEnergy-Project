import paho.mqtt.client as mqtt
import time

# --- CONFIGURATION ---
# Replace these with your actual HiveMQ cluster details
BROKER_URL = "6b4a52d8c44e4cca84dca80be286ae8e.s1.eu.hivemq.cloud" 
PORT = 8883
USERNAME = "zerotraffic89-+._"
PASSWORD = "Zerotraffic890#"

# --- MQTT SETUP ---
client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set() # Required for secure HiveMQ Cloud connections

print("Connecting to broker...")
client.connect(BROKER_URL, PORT, keepalive=60)
client.loop_start()

# --- PUBLISH ---
topic = "meter/data/token"
payload = "1234-5678-9012-3456"

print(f"Attempting to publish to {topic}...")
result = client.publish(topic, payload)

# Wait to ensure the message is delivered before the script exits
result.wait_for_publish()
print("Message published successfully.")

# Adding a sleep to keep the connection open long enough for the subscriber
time.sleep(10) 

client.loop_stop()
client.disconnect()
print("Disconnected.")