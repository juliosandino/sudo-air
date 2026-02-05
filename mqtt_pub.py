import os
import ssl

import paho.mqtt.publish as publish
from dotenv import load_dotenv

load_dotenv()

# MQTT broker settings
broker = "mqtt.rat395splunkler.space"  # No https:// prefix
port = 443
username = os.getenv("MQTT_USERNAME")
password = os.getenv("MQTT_PASSWORD")

topic = "paho/test/topic"
message = "Hello from mqtt_pub.py!"

publish.single(
    topic,
    message,
    hostname=broker,
    port=port,
    auth={"username": username, "password": password},
    transport="websockets",
    tls={
        "ca_certs": None,
        "certfile": None,
        "keyfile": None,
        "cert_reqs": ssl.CERT_REQUIRED,
        "tls_version": ssl.PROTOCOL_TLS,
    },
)
print(f"Published message: '{message}' to topic: '{topic}' on broker: {broker}:{port}")
