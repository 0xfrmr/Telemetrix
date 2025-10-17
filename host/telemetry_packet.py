# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class TelemetryPacket(KaitaiStruct):
    def __init__(self, _io, _parent=None, _root=None):
        super(TelemetryPacket, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.header = self._io.read_bytes(3)
        if not self.header == b"\x54\x4C\x4D":
            raise kaitaistruct.ValidationNotEqualError(b"\x54\x4C\x4D", self.header, self._io, u"/seq/0")
        self.version = self._io.read_u1()
        self.timestamp = self._io.read_u4le()
        self.sensor_id = self._io.read_u1()
        self.temperature = self._io.read_f4le()
        self.humidity = self._io.read_f4le()
        self.battery = self._io.read_u1()
        self.checksum = self._io.read_u1()


    def _fetch_instances(self):
        pass


