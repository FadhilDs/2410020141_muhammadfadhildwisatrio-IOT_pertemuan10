# Dashboard Node-RED untuk Kontrol Relay dan Monitoring Suhu

Tugas Individu Materi 10 - IoT

- Nama : Muhammad Fadhil Dwi Satrio
- NIM  : 2410020141

## Arsitektur
Python (pengganti ESP32) <-> Mosquitto (MQTT) <-> Node-RED Dashboard

| Fungsi | Topik | Arah |
|---|---|---|
| Suhu | `iot/2410020141/sensor/suhu` | Python -> Node-RED |
| Relay (GPIO 26) | `iot/2410020141/aktuator/relay` | Node-RED -> Python |
| PWM LED (GPIO 2) | `iot/2410020141/aktuator/pwm` | Node-RED -> Python |


## Isi Repository
- `iot_device_tugas.py` : kode perangkat (publish suhu tiap 3 detik, relay ON/OFF, PWM 0-255)
- `flow-tugas-2410020141.json` : flow Node-RED
- `screenshot/` : screenshot dashboard
- `video/` : video demo (maks. 60 detik)

## Cara Menjalankan
1. Jalankan Mosquitto: `mosquitto -v`
2. `pip install paho-mqtt`
3. `python iot_device_tugas.py`
4. Jalankan `node-red`, import `flow-tugas-2410020141.json`, Deploy
5. Buka `http://localhost:1880/ui`

## Screenshot Dashboard
Dashboard berjalan: gauge suhu, switch relay, dan slider PWM.

![Dashboard](screenshot/dashboard.png)

## Video Demo
Video kontrol dari dashboard ke perangkat (maks. 60 detik): [video/demo.mp4](video/demo.mp4)
