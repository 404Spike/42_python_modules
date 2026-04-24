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


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None: ...


class CSVExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values = [val for (_, val) in data]
        csv_line = ",".join(values)

        print("CSV Output:")
        print(csv_line)


class JSONExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        json_items = [f'"item_{rank}": "{val}"' for rank, val in data]
        json_line = "{" + ", ".join(json_items) + "}"

        print("JSON Output:")
        print(json_line)


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if not isinstance(proc, DataProcessor):
            raise TypeError(
                f"'{type(proc).__name__}' is not "
                f"an instance from DataProcessor"
            )
        else:
            self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for data in stream:
            for proc in self.processors:
                if proc.validate(data):
                    proc.ingest(data)
                    break
            else:
                print(f"DataStream error - "
                      f"Can't process element in stream: {data}")

    def print_processors_stats(self) -> None:
        if len(self.processors) == 0:
            print("No processor found, no data\n")
        else:
            for proc in self.processors:
                print(
                    f"{type(proc).__name__}: total {proc.index} items "
                    f"processed, remaining {len(proc.processed)} on processor"
                )

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processors:
            batch_data: list[tuple[int, str]] = []

            for _ in range(nb):
                item = proc.output()
                batch_data.append(item)

            filtered_batch = [(x, y) for (x, y) in batch_data if x != -1]
            if filtered_batch:
                plugin.process_output(filtered_batch)


def print_stats(stream: DataStream) -> None:
    print("\n== DataStream statistics ==")
    stream.print_processors_stats()


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")
    try:
        print("Initialize Data Stream...")
        obj = DataStream()
        print_stats(obj)
        print("Registering Processors\n")
        num = NumericProcessor()
        txt = TextProcessor()
        log = LogProcessor()
        batch = [
            "Hello world",
            [3.14, -1, 2.71],
            [
                {
                    "log_level": "WARNING",
                    "log_message": "Telnet access! Use ssh instead",
                },
                {"log_level": "INFO", "log_message": "User wil is connected"},
            ],
            42,
            ["Hi", "five"],
        ]
        obj.register_processor(num)
        obj.register_processor(txt)
        obj.register_processor(log)
        print("Send first batch of data on stream:", batch)
        obj.process_stream(batch)
        print_stats(obj)
        print("\nSend 3 processed data from each processor to a CSV plugin:")
        csv = CSVExportPlugin()
        obj.output_pipeline(3, csv)
        print_stats(obj)
        batch_2 = [
            21,
            ["I love AI", "LLMs are wonderful", "Stay healthy"],
            [
                {"log_level": "ERROR", "log_message": "500 server crash"},
                {
                    "log_level": "NOTICE",
                    "log_message": "Certificate expires in 10 days",
                },
            ],
            [32, 42, 64, 84, 128, 168],
            "World hello",
        ]
        print("\nSend another batch of data:", batch_2)
        obj.process_stream(batch_2)

        print("\nSend 5 processed data from each processor to a JSON plugin:")
        jsn = JSONExportPlugin()
        obj.output_pipeline(5, jsn)
        print_stats(obj)
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
