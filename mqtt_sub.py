import datetime
import os

import paho.mqtt.client as mqtt
from dotenv import load_dotenv
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

load_dotenv()

# MQTT broker settings
broker = "mosquitto"
port = 1883
username = os.getenv("MQTT_USERNAME")
password = os.getenv("MQTT_PASSWORD")

# Influxdb settings
bucket = os.getenv("INFLUXDB_BUCKET")
token = os.environ.get("INFLUXDB_TOKEN")
org = os.getenv("INFLUXDB_ORG")
url = os.getenv("INFLUXDB_URL", "http://localhost:8086")

write_client = InfluxDBClient(url=url, token=token, org=org)
write_api = write_client.write_api(write_options=SYNCHRONOUS)


def on_connect(client, userdata, flags, rc, properties=None):
    print(f"Connected with result code {rc}")
    # Subscribe to all topics after connecting
    client.subscribe("/devices/#")
    print("Subscribed to device topics (/devices/#)")


def on_message(client, userdata, msg):
    raw_message = msg.payload.decode()
    print(f"Received message: '{raw_message}' on topic: '{msg.topic}'")
    raw_message = raw_message.replace("true", "True").replace("false", "False")
    point = eval(raw_message)
    if point["file"] != "data.qo":
        print("Ignoring non-data.qo message")
        return
    dt = datetime.datetime.fromtimestamp(point["when"])
    p = (
        Point("aqi")
        .tag("device", point["device"])
        .field("best_lat", point["best_lat"])
        .field("best_lon", point["best_lon"])
        .field("pm02_5", point["body"]["pm02_5"])
        .field("pm10_0", point["body"]["pm10_0"])
        .field("temperature", int(point["body"]["temperature"]))
        .field("voltage", point["body"]["voltage"])
        .time(dt)
    )
    write_api.write(bucket=bucket, org=os.getenv("INFLUXDB_ORG"), record=p)


# Create client with persistent session
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(username, password)

client.on_connect = on_connect
client.on_message = on_message

print(f"Connecting to {broker}:{port}...")
client.connect(broker, port, keepalive=60)

# Blocking loop - stays connected and receives messages
client.loop_forever()
