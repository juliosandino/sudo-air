import random
import json
import datetime
import influxdb_client, os, time
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

# Get this from your Influx DB dashboard
token = os.environ.get("INFLUXDB_TOKEN")
org = "Test Ground"
url = "http://localhost:8086"

write_client = influxdb_client.InfluxDBClient(url=url, token=token, org=org)
write_api = write_client.write_api(write_options=SYNCHRONOUS)

# change this!
bucket="Test Bucket"


def main():
    # read json file (only 140kB)
    aqi_data = {}
    with open("data.json", "r") as dfile:
        aqi_data = json.load(dfile)
   
    points_to_push = []
    for point in aqi_data:
        dt = datetime.datetime.fromtimestamp(point["when"])
        p = (
            Point("aqi")
            .tag("id", "node10")
            .tag("device", point["device"])
            .field("best_lat", point["best_lat"])
            .field("best_lon", point["best_lon"])
            .field("pm02_5", point["body"]["pm02_5"])
            .field("pm10_0", point["body"]["pm10_0"])
            .field("temperature", point["body"]["temperature"])
            .field("voltage", point["body"]["voltage"])
            .time(dt)                
        )
        points_to_push.append(p)

    for ptp in points_to_push:
        write_api.write(bucket=bucket, org="Test Ground", record=ptp)

if __name__ == "__main__":
    main()
