# Wind Turbine Monitoring System
# System Configuration

DEVICE_NAME = "Wind_Turbine_Red6"

# Sensor config
SIMULATION_MODE = True
SAMPLE_INTERVAL = 1
LOG_INTERVAL = 6
MAGNETS_PER_REVOLUTION = 1

# Network config
HTTP_PORT = 80
HTTPS_PORT = 443

# Storage config
SUCCESS_LOG = "success.log"
ERROR_LOG = "error.log"
SD_MOUNT = "/sd"

# Energy tracking 
ENERGY_PERIOD = 86400

# INA219 configuration
I2C_SDA = 21
I2C_SCL = 22
I2C_FREQ = 100000
INA219_ADDRESS = 0x40

# RPM sensor configuration
RPM_PIN = 27
RPM_PULLUP = True

# Status LED
LED_PIN = 14

# MicroSD configuration 
# If using board w/GPIO 5 designated bootstrapping pin verify SD card does not interfere with boot process. 
# If so, consider using a different GPIO pin for SD card CS as per your board specs or verify SD card is not present during boot.

SD_ENABLED = False
SD_SPI_ID = 2
SD_SCK = 18
SD_MISO = 19
SD_MOSI = 23
SD_CS = 5

# Storage intervals
ARCHIVE_INTERVAL = 86400
TELEMETRY_FILE = "telemetry.csv"

# Network storage configuration
REMOTE_LOGGING_ENABLED = True
TELEMETRY_ENDPOINT = "/api/telemetry"