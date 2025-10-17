meta:
  id: telemetry_packet
  title: Simple telemetry packet
  endian: le

seq:
  - id: header
    contents: "TLM"
  - id: version
    type: u1
  - id: timestamp
    type: u4
  - id: sensor_id
    type: u1
  - id: temperature
    type: f4
  - id: humidity
    type: f4
  - id: battery
    type: u1
  - id: checksum
    type: u1
