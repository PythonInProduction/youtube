import config
from config import CHANNELS, RETRIES

if __name__ == "__main__":
    config.RETRIES = 0
    print(config.RETRIES, RETRIES)
    config.CHANNELS.append("#ops")
    print(config.CHANNELS, CHANNELS)
    config.CHANNELS = ["#test"]
    print(config.CHANNELS, CHANNELS)
