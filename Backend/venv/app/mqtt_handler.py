# from paho.mqtt import client as mqtt_client
# import ssl
# import logging
# import time

# # Enable debug logging
# logging.basicConfig(level=logging.INFO)
# print("🚀 Starting MQTT Client...")

# BROKER = "a3b15814751f4c2f95b608277e11cd21.s1.eu.hivemq.cloud"
# PORT = 8883
# USERNAME = "Harshan_R"
# PASSWORD = "Harshan@123"
# TOPIC = "home/relay"

# # ✅ Connection callback
# def on_connect(client, userdata, flags, rc, properties=None):
#     print(f"🔹 on_connect rc={rc}")
#     if rc == 0:
#         print("✅ Connected successfully!")
#         client.subscribe(TOPIC)
#     else:
#         print(f"❌ Failed to connect, return code {rc}")

# # ✅ Message callback
# def on_message(client, userdata, msg):
#     payload = msg.payload.decode()
#     print(f"📩 Received '{payload}' on topic '{msg.topic}'")

# # ✅ Setup client
# client = mqtt_client.Client(client_id="publisher-subscriber", protocol=mqtt_client.MQTTv311)
# client.username_pw_set(USERNAME, PASSWORD)
# client.tls_set(tls_version=ssl.PROTOCOL_TLS_CLIENT)

# client.on_connect = on_connect
# client.on_message = on_message

# client.connect(BROKER, PORT)

# # ✅ Background network loop
# client.loop_start()

# # ✅ Publish test messages every 5 seconds
# try:
#     counter = 1
#     while True:
#         message = f"OFF"
#         result = client.publish(TOPIC, message)
#         status = result[0]
#         if status == 0:
#             print(f"📤 Sent '{message}' to topic '{TOPIC}'")
#         else:
#             print(f"⚠️ Failed to send message to topic {TOPIC}")
#         counter += 1
#         time.sleep(5)
# except KeyboardInterrupt:
#     print("🛑 Stopping client...")
#     client.loop_stop()
#     client.disconnect()
from paho.mqtt import client as mqtt_client
import ssl
import logging

# Enable debug logging
logging.basicConfig(level=logging.INFO)
print("🚀 Starting MQTT Client...")

BROKER = "a3b15814751f4c2f95b608277e11cd21.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "Harshan_R"
PASSWORD = "Harshan@123"
TOPIC = "home/relay"

# ✅ Connection callback
def on_connect(client, userdata, flags, rc, properties=None):
    print(f"🔹 on_connect rc={rc}")
    if rc == 0:
        print("✅ Connected successfully!")
        client.subscribe(TOPIC)
    else:
        print(f"❌ Failed to connect, return code {rc}")

# ✅ Message callback
def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"📩 Received '{payload}' on topic '{msg.topic}'")

# ✅ Setup client
client = mqtt_client.Client(client_id="publisher-subscriber", protocol=mqtt_client.MQTTv311)
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set(tls_version=ssl.PROTOCOL_TLS_CLIENT)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_start()

# ✅ Send ON/OFF based on user input
try:
    while True:
        message = input("👉 Type ON or OFF: ").strip().upper()
        if message in ["ON", "OFF"]:
            result = client.publish(TOPIC, message)
            if result[0] == 0:
                print(f"📤 Sent '{message}' to topic '{TOPIC}'")
            else:
                print(f"⚠️ Failed to send message to topic {TOPIC}")
        else:
            print("⚠️ Please type only ON or OFF")
except KeyboardInterrupt:
    print("🛑 Stopping client...")
    client.loop_stop()
    client.disconnect()
