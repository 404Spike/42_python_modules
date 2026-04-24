from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.ingested: typing.Optional[tuple[int, str]] = None
        self.index: int = 0
        self.popped: int = 0
        self.processed: list[str] = []

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.processed:
            return (-1, "")
        self.ingested = (self.popped, self.processed.pop(0))
        self.popped += 1
        return self.ingested


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            for value in data:
                if not isinstance(value, (int, float)):
                    return False
        elif not isinstance(data, (int, float)):
            return False
        return True

    def ingest(
            self,
            data: int | float | list[int] | list[float] | list[int | float]
         ) -> None:
        try:
            if not self.validate(data):
                raise Exception("Got exception: Improper numeric data")
            if isinstance(data, list):
                for n in data:
                    self.processed.append(str(n))
                    self.index += 1
            else:
                self.processed.append(str(data))
                self.index += 1

        except Exception as e:
            print(e)


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            for n in data:
                if not isinstance(n, str):
                    return False
        elif not isinstance(data, str):
            return False
        return True

    def ingest(self, data: list[str] | str) -> None:
        try:
            if not self.validate(data):
                raise Exception("Got exception: Improper text data")
            if isinstance(data, list):
                for s in data:
                    self.processed.append(s)
                    self.index += 1
            else:
                self.processed.append(data)
                self.index += 1

        except Exception as e:
            print(e)


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, list):
            for n in data:
                if not isinstance(n, dict):
                    return False
        elif not isinstance(data, dict):
            return False
        return True

    def ingest(self, data: list[dict] | dict) -> None:
        try:
            if not self.validate(data):
                raise Exception("Got exception: Improper log data")
            if isinstance(data, list):
                for d in data:
                    message = list(d.values())
                    message_str = f"{message[0]}: {message[1]}"
                    self.processed.append(message_str)
                    self.index += 1
            else:
                message = list(data.values())
                message_str = f"{message[0]}: {message[1]}"
                self.processed.append(message_str)
                self.index += 1

        except Exception as e:
            print(e)


def numeric() -> None:
    print("Testing Numeric Processor...")
    num = NumericProcessor()
    data = [1, 2, 3, 4, 5]
    print("Trying to validate input '42':", num.validate(42))
    print("Trying to validate input 'Hello':", num.validate("Hello"))
    print("Test invalid ingestion of string 'foo' without prior validation:")
    num.ingest("foo")
    print("Processing data:", data)
    print("Extracting 3 values...")
    try:
        if not num.validate(data):
            raise Exception("Got exception: Improper numeric data")
        num.ingest(data)
        for i in range(0, 3):
            x, y = num.output()
            print(f"Numeric value {x}: {y}")
    except Exception as e:
        print(e)
    print()


def text() -> None:
    print("Testing Text Processor...")
    txt = TextProcessor()
    data = ["Hello", "Nexus", "World"]
    print("Trying to validate input '42':", txt.validate(42))
    print("Processing data:", data)
    print("Extracting 1 value...")
    try:
        if not txt.validate(data):
            raise Exception("Got exception: Improper text data")
        txt.ingest(data)
        x, y = txt.output()
        print(f"Text value {x}: {y}")
    except Exception as e:
        print(e)
    print()


def logs() -> None:
    print("Testing Log Processor...")
    log = LogProcessor()
    data = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print("Trying to validate input 'Hello':", log.validate(42))
    print("Processing data:", data)
    print("Extracting 2 values...")
    try:
        if not log.validate(data):
            raise Exception("Got exception: Improper log data")
        for n in range(0, 2):
            log.ingest(data)
            x, y = log.output()
            print(f"Log entry {x}: {y}")
    except Exception as e:
        print(e)


def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")
    try:
        numeric()
        text()
        logs()
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
