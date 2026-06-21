def valur(tmp: str) -> int:
    temp = int(tmp)
    if temp > 40:
        raise ValueError(f" {temp}°C is too hot for plants (max 40°C)")
    if temp < 0:
        raise ValueError(f" {temp}°C is too cold for plants (min 0°C)")

    return temp


def main() -> None:
    print("=== Garden Temperature Checker ===\n")
    for tmp in ["25", "abc", "100", '-50']:
        print(f"Input data is '{tmp}'")
        try:
            res = valur(tmp)
            print(f"Temperature is now {res}°C\n")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
