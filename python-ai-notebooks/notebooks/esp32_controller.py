"""
================================================================================
  ESP32Controller
  Thread-safe USB-Serial bridge between Flask and the ESP32 firmware.

  - Auto-discovers the ESP32 port across platforms (CP210, CH340, native USB).
  - Reconnects on transient errors.
  - Safe to call from multiple Flask worker threads.
================================================================================
"""

import time
import threading
import serial
import serial.tools.list_ports


class ESP32Controller:
    # Known USB-to-UART chip identifiers that show up on most ESP32 boards.
    PORT_KEYWORDS = (
        "esp32",
        "cp210",
        "ch340",
        "ch341",
        "usb serial",
        "silicon labs",
        "ftdi",
    )

    def __init__(self, port=None, baudrate=115200, reconnect_delay=1.5):
        self.port = port
        self.baudrate = baudrate
        self.reconnect_delay = reconnect_delay
        self._serial = None
        self._lock = threading.Lock()
        self._last_connect_attempt = 0.0

    # ------------------------------------------------------------------ #
    #  Port discovery
    # ------------------------------------------------------------------ #
    def find_port(self):
        """Return the first port that looks like an ESP32, else None."""
        try:
            ports = serial.tools.list_ports.comports()
        except Exception as e:
            print("[ESP32] port enumeration failed:", e)
            return None
        for p in ports:
            haystack = (
                (p.description or "") + " " + (p.manufacturer or "")
            ).lower()
            for kw in self.PORT_KEYWORDS:
                if kw in haystack:
                    return p.device
        return None

    def list_ports(self):
        """Diagnostic: list every serial port the OS sees."""
        rows = []
        for p in serial.tools.list_ports.comports():
            rows.append(
                {
                    "device": p.device,
                    "description": p.description,
                    "manufacturer": p.manufacturer,
                }
            )
        return rows

    # ------------------------------------------------------------------ #
    #  Connection lifecycle
    # ------------------------------------------------------------------ #
    def is_connected(self):
        return self._serial is not None and self._serial.is_open

    def connect(self, force=False):
        """
        Open the serial port. Safe to call repeatedly; throttles retries
        so we don't spam the OS when the cable is unplugged.
        """
        with self._lock:
            if self.is_connected() and not force:
                return True

            # throttle reconnect attempts
            now = time.time()
            if not force and (now - self._last_connect_attempt) < self.reconnect_delay:
                return self.is_connected()
            self._last_connect_attempt = now

            if not self.port:
                self.port = self.find_port()
            if not self.port:
                return False

            try:
                self._serial = serial.Serial(
                    port=self.port,
                    baudrate=self.baudrate,
                    timeout=1,
                    write_timeout=1,
                )
                # ESP32 resets on open; let the boot banner flush.
                time.sleep(2.0)
                self._serial.reset_input_buffer()
                print("[ESP32] connected on", self.port)
                return True
            except Exception as e:
                print("[ESP32] connect failed:", e)
                self._serial = None
                return False

    def close(self):
        with self._lock:
            if self._serial:
                try:
                    self._serial.close()
                except Exception:
                    pass
                self._serial = None
                print("[ESP32] closed")

    # ------------------------------------------------------------------ #
    #  Command transport
    # ------------------------------------------------------------------ #
    def send(self, command):
        """
        Send a single newline-terminated command. Returns True on success.
        Auto-reconnects once on a dropped connection.
        """
        cmd = (command or "").strip()
        if not cmd:
            return False

        with self._lock:
            if not self.is_connected():
                ok = self._open_locked()
                if not ok:
                    return False
            try:
                payload = (cmd + "\n").encode("utf-8")
                self._serial.write(payload)
                self._serial.flush()
                print(f"[ESP32] -> {cmd}")
                return True
            except Exception as e:
                print("[ESP32] send failed:", e)
                # drop handle and try one reconnect
                self._safe_close_locked()
                try:
                    if self._open_locked():
                        self._serial.write(payload)
                        self._serial.flush()
                        return True
                except Exception as e2:
                    print("[ESP32] reconnect-send failed:", e2)
                    self._safe_close_locked()
                return False

    def _open_locked(self):
        if not self.port:
            self.port = self.find_port()
        if not self.port:
            return False
        try:
            self._serial = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=1,
                write_timeout=1,
            )
            time.sleep(2.0)
            self._serial.reset_input_buffer()
            print("[ESP32] (re)connected on", self.port)
            return True
        except Exception as e:
            print("[ESP32] open failed:", e)
            self._serial = None
            return False

    def _safe_close_locked(self):
        if self._serial:
            try:
                self._serial.close()
            except Exception:
                pass
            self._serial = None
