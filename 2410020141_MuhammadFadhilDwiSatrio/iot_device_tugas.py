"""
Tugas Individu Materi 10 - Perangkat IoT (pengganti ESP32) dengan Python.
- Publish suhu (simulasi DHT22) setiap 3 detik
- Relay (GPIO 26): menerima "ON"/"OFF"
- PWM LED (GPIO 2): menerima nilai 0-255
GANTI NIM di bawah dengan NIM kamu.
"""
import time
import random
import threading
import paho.mqtt.client as mqtt

# ================= KONFIGURASI =================
NIM = "2410020141"
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_CLIENT_ID = f"PythonDevice-{NIM}"

TOPIC_SUHU = f"iot/{NIM}/sensor/suhu"
TOPIC_RELAY = f"iot/{NIM}/aktuator/relay"
TOPIC_PWM = f"iot/{NIM}/aktuator/pwm"

PIN_RELAY = 26
PIN_PWM_LED = 2
INTERVAL_PUBLISH = 3             # detik

relay_state = "OFF"
pwm_value = 0


# ================= CALLBACK MQTT =================
def on_connect(client, userdata, flags, rc, *args):
    if rc == 0:
        print("[MQTT] Terhubung ke broker")
        client.subscribe([(TOPIC_RELAY, 0), (TOPIC_PWM, 0)])
        print(f"[MQTT] Subscribe: {TOPIC_RELAY}")
        print(f"[MQTT] Subscribe: {TOPIC_PWM}")
    else:
        print(f"[MQTT] Gagal terhubung, kode: {rc}")


def on_message(client, userdata, msg):
    global relay_state, pwm_value
    payload = msg.payload.decode("utf-8").strip()
    print(f"[MQTT] Pesan masuk [{msg.topic}]: {payload}")

    if msg.topic == TOPIC_RELAY:
        if payload.upper() in ("ON", "1"):
            relay_state = "ON"
            print(f"[RELAY] GPIO {PIN_RELAY} -> HIGH (RELAY ON)")
        elif payload.upper() in ("OFF", "0"):
            relay_state = "OFF"
            print(f"[RELAY] GPIO {PIN_RELAY} -> LOW (RELAY OFF)")
        else:
            print(f"[RELAY] Perintah tidak dikenal: {payload}")

    elif msg.topic == TOPIC_PWM:
        try:
            nilai = int(float(payload))
        except ValueError:
            print(f"[PWM] Nilai tidak valid: {payload}")
            return
        pwm_value = max(0, min(255, nilai))      # batasi 0-255
        persen = round(pwm_value / 255 * 100)
        bar = "#" * (pwm_value // 13)
        print(f"[PWM] GPIO {PIN_PWM_LED} -> {pwm_value}/255 ({persen}%) [{bar:<20}]")


def on_disconnect(client, userdata, *args):
    print("[MQTT] Terputus. Mencoba reconnect...")


# ================= SENSOR =================
def baca_suhu():
    """Simulasi DHT22. Untuk hardware asli (Raspberry Pi) ganti dengan Adafruit_DHT."""
    return round(27.0 + random.uniform(-1.5, 1.5), 2)


def publish_loop(client):
    while True:
        try:
            suhu = baca_suhu()
            if suhu is not None:
                client.publish(TOPIC_SUHU, str(suhu), qos=0)
                print(f"[SENSOR] Publish suhu: {TOPIC_SUHU} -> {suhu} °C")
        except Exception as e:
            print(f"[SENSOR] Error: {e}")
        time.sleep(INTERVAL_PUBLISH)


# ================= MAIN =================
def main():
    try:
        client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2,
                             client_id=MQTT_CLIENT_ID, protocol=mqtt.MQTTv311)
    except AttributeError:  # paho-mqtt 1.x
        client = mqtt.Client(client_id=MQTT_CLIENT_ID, protocol=mqtt.MQTTv311)

    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect
    client.reconnect_delay_set(min_delay=1, max_delay=30)

    print(f"[MQTT] Menghubungkan ke {MQTT_BROKER}:{MQTT_PORT}...")
    client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
    client.loop_start()
    time.sleep(1)

    threading.Thread(target=publish_loop, args=(client,), daemon=True).start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n[MAIN] Menghentikan program...")
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
