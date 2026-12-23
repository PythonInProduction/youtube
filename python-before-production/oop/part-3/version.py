class Version:
    def __init__(self, text: str) -> None:
        self.parts = tuple(int(part) for part in text.split("."))

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Version) and self.parts == other.parts

    def __lt__(self, other: Version) -> bool:
        return self.parts < other.parts

    def __repr__(self) -> str:
        return f"Version('{'.'.join(map(str, self.parts))}')"

if __name__ == "__main__":
    print("1.10" < "1.9")
    print(Version("1.10") < Version("1.9"))
    print(max(Version("1.10"), Version("1.9")))
