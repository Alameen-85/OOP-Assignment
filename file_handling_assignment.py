# file_handling_assignment.py

def write_to_file():
    try:
        with open("student_data.txt", "w") as file:
            file.write("Alice - 85\n")
            file.write("John - 92\n")
            file.write("Sarah - 78\n")
            file.write("Mark - 88\n")
            file.write("Jane - 95\n")
        print("✅ Data written successfully into student_data.txt")
    except Exception as e:
        print(f"⚠️ Error while writing to file: {e}")


def read_from_file():
    try:
        with open("student_data.txt", "r") as file:
            lines = file.readlines()
            print("\n📖 Reading from file:")
            for i, line in enumerate(lines, start=1):
                print(f"Line {i}: {line.strip()}")
    except FileNotFoundError:
        print("⚠️ File not found. Please run the write_to_file() function first.")
    except Exception as e:
        print(f"⚠️ Error while reading from file: {e}")


def main():
    write_to_file()
    read_from_file()


if __name__ == "__main__":
    main()
