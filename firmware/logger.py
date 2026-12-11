# Wind Turbine Monitoring System
# Persistent System Logging

import time
import json

from config import SUCCESS_LOG, ERROR_LOG


class Logger:

    def get_timestamp(self):

        t = time.localtime()

        return "{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(
            t[0], t[1], t[2],
            t[3], t[4], t[5]
        )

    def write_log(self, filename, level, message):

        entry = {
            "timestamp": self.get_timestamp(),
            "level": level,
            "message": message
        }

        try:

            with open(filename, "a") as file:
                file.write(json.dumps(entry) + "\n")

            print(level, message)

            return True

        except OSError as error:

            print("Logging failure:", error)

            return False

    def success(self, message):

        return self.write_log(
            SUCCESS_LOG,
            "SUCCESS",
            message
        )

    def error(self, message):

        return self.write_log(
            ERROR_LOG,
            "ERROR",
            message
        )

    def telemetry(self, data):

        return self.success(data)