import sys
from host.telemetry_packet import TelemetryPacket
from kaitaistruct import KaitaiStream
from io import BytesIO
from datetime import datetime

PACKET_SIZE = 19
LOG_PATH = "host/telemetry_log.csv"

def compute_checksum_bytes(b):
    return sum(b[:-1]) & 0xFF

def parse_stream(path):
    with open(path, "rb") as f:
        idx = 0
        # ensure CSV has header
        with open(LOG_PATH, "a") as log:
            if log.tell() == 0:
                log.write("index,timestamp_iso,timestamp_unix,sensor_id,temperature,humidity,battery,checksum,checksum_calc,ok\n")

        while True:
            chunk = f.read(PACKET_SIZE)
            if not chunk:
                break
            if len(chunk) < PACKET_SIZE:
                print("Incomplete trailing bytes:", len(chunk))
                break
            pkt = TelemetryPacket(KaitaiStream(BytesIO(chunk)))
            chk_calc = compute_checksum_bytes(chunk)
            ok = "OK" if chk_calc == pkt.checksum else "BAD"
            ts_iso = datetime.fromtimestamp(pkt.timestamp).isoformat()
            print(f"[{idx}] ts={pkt.timestamp} ({ts_iso}) id={pkt.sensor_id} temp={pkt.temperature:.2f}C hum={pkt.humidity:.2f}% bat={pkt.battery}% chk={pkt.checksum} (calc {chk_calc}) {ok}")

            # append to CSV
            with open(LOG_PATH, "a") as log:
                log.write(f"{idx},{ts_iso},{pkt.timestamp},{pkt.sensor_id},{pkt.temperature},{pkt.humidity},{pkt.battery},{pkt.checksum},{chk_calc},{ok}\n")

            idx += 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m host.host_reader <file_or_pipe>")
        sys.exit(1)
    parse_stream(sys.argv[1])


