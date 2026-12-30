import sys

import config
import notifier

if __name__ == "__main__":
    print(sys.modules["config"] is config)
    config.CHANNEL = "#test"
    notifier.send("disk full")
