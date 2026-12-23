import sys

import config
from config import config as same_config

if __name__ == "__main__":
    print(config.config is same_config)
    print(sys.modules["config"] is config)
