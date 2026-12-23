class NonNegative:
    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name

    def __get__(self, instance: object, owner: type | None = None) -> int:
        return vars(instance)[self.name]

    def __set__(self, instance: object, value: int) -> None:
        if value < 0:
            raise ValueError(f"{self.name} must not be negative")
        vars(instance)[self.name] = value

class AlertRule:
    threshold = NonNegative()
    cooldown = NonNegative()

    def __init__(self, threshold: int, cooldown: int) -> None:
        self.threshold = threshold
        self.cooldown = cooldown

if __name__ == "__main__":
    rule = AlertRule(90, 300)
    print(rule.threshold, rule.cooldown)
    AlertRule(90, -5)
