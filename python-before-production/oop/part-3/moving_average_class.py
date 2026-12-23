from collections import deque
from statistics import fmean

class MovingAverage:
    def __init__(self, n: int) -> None:
        self.window: deque[int] = deque(maxlen=n)

    def __call__(self, value: int) -> float:
        self.window.append(value)
        return fmean(self.window)

if __name__ == "__main__":
    average = MovingAverage(2)
    print(average(10))
    print(average(20))
    print(average(30))
    print(average.window)
