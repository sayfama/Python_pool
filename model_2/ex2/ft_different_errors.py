def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "ecole" + 42 + 13.37
    else:
        return


def main() -> None:
    print("=== Garden Error Types Demo ===")
    for arr in [0, 1, 2, 3, 4]:
        print(f"Testing operation {arr}...")

        try:
            garden_operations(arr)
            print("Operation completed successfully\n")

        except ValueError as e:
            print(f"Caught ValueError: {e}")

        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")

        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")

        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print("All error types tested successfully!")


if __name__ == "__main__":
    main()
