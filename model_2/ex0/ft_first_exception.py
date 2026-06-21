def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def main() -> None:
    print("=== Garden Temperature ===\n")

    for temp in ["25", "abc"]:
        print(f"Input data is '{temp}'")
        try:
            result = input_temperature(temp)
            print(f"Temperature is now {result}°C\n")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
