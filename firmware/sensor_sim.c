// firmware/sensor_sim_loop.c
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <unistd.h> // for sleep

#pragma pack(push,1)
typedef struct {
    uint8_t header[3];
    uint8_t version;
    uint32_t timestamp;
    uint8_t sensor_id;
    float temperature;
    float humidity;
    uint8_t battery;
    uint8_t checksum;
} __attribute__((packed)) TelemetryPacket;
#pragma pack(pop)

uint8_t compute_checksum(const uint8_t *buf, size_t n) {
    uint32_t s = 0;
    for (size_t i=0;i<n;i++) s += buf[i];
    return (uint8_t)(s & 0xFF);
}

int main(int argc, char **argv){
    const char *out = "telemetry_stream.bin";
    int count = 0;
    if (argc > 1) out = argv[1];
    if (argc > 2) count = atoi(argv[2]); // 0 => infinite
    FILE *f = fopen(out, "wb");
    if (!f) { perror("fopen"); return 1; }

    int pkt = 0;
    while (count == 0 ? 1 : pkt < count) {
        TelemetryPacket p;
        memcpy(p.header, "TLM", 3);
        p.version = 1;
        p.timestamp = (uint32_t)time(NULL);
        p.sensor_id = (uint8_t)((pkt % 255) + 1);
        p.temperature = 20.0f + (pkt % 10) * 0.5f;
        p.humidity = 40.0f + (pkt % 20) * 0.7f;
        p.battery = (uint8_t)(95 - (pkt % 50));
        // compute checksum over all bytes except last
        uint8_t *bytes = (uint8_t*)&p;
        p.checksum = compute_checksum(bytes, sizeof(TelemetryPacket)-1);

        fwrite(&p, sizeof(TelemetryPacket), 1, f);
        fflush(f);

        pkt++;
        sleep(1); // 1 second between packets; change as desired
    }
    fclose(f);
    return 0;
}
