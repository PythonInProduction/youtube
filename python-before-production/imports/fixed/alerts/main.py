from alerts import limiter

if __name__ == "__main__":
    limiter.dispatch("disk full")
