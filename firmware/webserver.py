import socket
import json

from config import HTTP_PORT, DEVICE_NAME, TELEMETRY_ENDPOINT


class WebServer:

    def __init__(self):

        self.server = socket.socket()

        self.server.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        self.server.bind(("0.0.0.0", HTTP_PORT))
        self.server.listen(3)
        self.server.setblocking(False)

        print("Web server listening on port", HTTP_PORT)

    def dashboard(self):

        return """
<!DOCTYPE html>
<html>
<head>

    <title>Wind Turbine Monitor</title>

    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <style>

        body {
            background: #101820;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 20px;
        }

        h1 {
            margin-top: 30px;
        }

        h2 {
            color: #9aabb8;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            grid-template-rows: repeat(2, 1fr);
            gap: 15px;
            max-width: 900px;
            margin: 30px auto;
        }

        .card {
            background: #202d38;
            border: 1px solid #405363;
            border-radius: 10px;
            padding: 20px;
            min-height: 140px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }

        .card h3 {
            margin: 0 0 15px;
        }

        .value {
            color: #39e6a3;
            font-size: 32px;
            font-weight: bold;
        }

        .unit {
            color: #9aabb8;
            margin-top: 8px;
            font-size: 16px;
        }

        #status {
            color: #39e6a3;
            margin-top: 25px;
        }

    </style>

</head>

<body>

<h1>Wind Turbine Monitoring System</h1>

<h2>""" + DEVICE_NAME + """</h2>

<div class="grid">

    <div class="card">
        <h3>Voltage</h3>
        <div class="value" id="voltage">--</div>
        <div class="unit">Volts (V)</div>
    </div>

    <div class="card">
        <h3>Current</h3>
        <div class="value" id="current">--</div>
        <div class="unit">Amps (A)</div>
    </div>

    <div class="card">
        <h3>Power</h3>
        <div class="value" id="power">--</div>
        <div class="unit">Watts (W)</div>
    </div>

    <div class="card">
        <h3>Rotational Speed</h3>
        <div class="value" id="rpm">--</div>
        <div class="unit">RPM</div>
    </div>

    <div class="card">
        <h3>24-Hour Energy</h3>
        <div class="value" id="energy">--</div>
        <div class="unit">Watt-hours (Wh)</div>
    </div>

    <div class="card">
        <h3>Peak Power</h3>
        <div class="value" id="peak">--</div>
        <div class="unit">Watts (W)</div>
    </div>

</div>

<p id="status">Connecting...</p>

<script>

async function update() {

    try {

        const response = await fetch('/api/telemetry');

        if (!response.ok) {
            throw new Error('HTTP request failed');
        }

        const data = await response.json();

        document.getElementById('voltage').textContent =
            data.voltage.toFixed(2);

        document.getElementById('current').textContent =
            data.current.toFixed(2);

        document.getElementById('power').textContent =
            data.power_w.toFixed(2);

        document.getElementById('rpm').textContent =
            data.rpm.toFixed(0);

        document.getElementById('energy').textContent =
            data.energy_wh.toFixed(3);

        document.getElementById('peak').textContent =
            data.peak_power_w.toFixed(2);

        document.getElementById('status').style.color =
            '#39e6a3';

        document.getElementById('status').textContent =
            'Online | Last update: ' +
            new Date().toLocaleTimeString();

    } catch (error) {

        document.getElementById('status').style.color =
            '#ff5555';

        document.getElementById('status').textContent =
            'Connection lost';

    }

    setTimeout(update, 1000);

}

update();

</script>

</body>
</html>
"""

    def handle_client(self, telemetry):

        try:

            client, address = self.server.accept()

        except OSError:

            return

        try:

            client.settimeout(1)

            request = client.recv(1024).decode()

            if not request:
                return

            parts = request.split(" ")

            if len(parts) < 2:
                return

            path = parts[1]

            if path == TELEMETRY_ENDPOINT:

                body = json.dumps(telemetry)
                content_type = "application/json"
                status = "200 OK"

            elif path == "/":

                body = self.dashboard()
                content_type = "text/html"
                status = "200 OK"

            else:

                body = "Not Found"
                content_type = "text/plain"
                status = "404 Not Found"

            payload = body.encode()

            header = (
                "HTTP/1.1 {}\r\n"
                "Content-Type: {}\r\n"
                "Content-Length: {}\r\n"
                "Cache-Control: no-store\r\n"
                "Connection: close\r\n\r\n"
            ).format(
                status,
                content_type,
                len(payload)
            )

            client.write(header.encode())
            client.write(payload)

        except Exception as error:

            print("Web server error:", error)

        finally:

            client.close()