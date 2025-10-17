#include <stdio.h>
#include <stdint.h>

#pragma pack(push, 1)
typedef struct __attribute__((__packed__)) {
    uint8_t header[3];
    uint8_t version;
    uint32_t timestamp;
    uint8_t sensor_id;
    float temperature;
    float humidity;
    uint8_t battery;
    uint8_t checksum;
} TelemetryPacket;

#pragma pack(pop)

uint8_t compute_checksum(TelemetryPacket *pkt) {
    uint8_t *bytes = (uint8_t *)pkt;
    uint8_t sum = 0;
    for (size_t i = 0; i < sizeof(TelemetryPacket) - 1; i++) {
        sum += bytes[i];
    }
    return sum;
}

int main(int argc, char *argv[]) {
    if (argc < 3) {
        printf("Usage: %s stream <pipe_path>\n", argv[0]);
        return 1;
    }

    FILE *pipe = fopen(argv[2], "wb");
    if (!pipe) {
        perror("Failed to open pipe");
        return 1;
    }

    printf("Streaming packets into %s ...\n", argv[2]);

    for (int i = 0; i < 20; i++) {  // send 20 packets as demo
        TelemetryPacket pkt = {
            .header = {'T', 'L', 'M'},
            .version = 1,
            .timestamp = 1760663577 + i,
            .sensor_id = i + 1,
            .temperature = 20.0f + i * 0.5f,
            .humidity = 40.0f + i * 0.7f,
            .battery = (uint8_t)(95 - i)
        };

        pkt.checksum = compute_checksum(&pkt);

        fwrite(&pkt, sizeof(TelemetryPacket), 1, pipe);
        fflush(pipe);
        usleep(500000);  // half a second delay
    }

    fclose(pipe);
    printf("Stream finished.\n");
    return 0;
}
