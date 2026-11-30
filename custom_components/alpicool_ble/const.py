"""Constants for the Alpicool BLE integration."""

from enum import IntEnum

DOMAIN = "alpicool_ble"

FRIDGE_RW_CHARACTERISTIC_UUID = "00001235-0000-1000-8000-00805f9b34fb"
FRIDGE_NOTIFY_UUID = "00001236-0000-1000-8000-00805f9b34fb"

# Right-zone temperature byte when the divider is out (no reading)
NO_SENSOR = 0x80

# --- Presets ---
# Every model has the same two run modes: Max (0) and Eco (1). Dual-zone models
# label them "Fridge" / "Freezer" in some apps, but the values are the same.
PRESET_ECO = "Eco"
PRESET_MAX = "Max"


class Request:
    """Possible Commands."""

    BIND = 0x00
    QUERY = 0x01
    SET = 0x02
    RESET = 0x04
    SET_LEFT = 0x05
    SET_RIGHT = 0x06


# Response codes
class Response(IntEnum):
    """Message Response Codes."""

    STATUS = 0x01
    BATTERY = 0x02


# Battery protection levels
class BatteryProtection(IntEnum):
    """Battery Protection Levels."""

    LOW = 0
    MEDIUM = 1
    HIGH = 2
