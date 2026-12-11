def crc_remainder(bits, generator):
    """Return the remainder from modulo-2 division."""
    dividend = [int(bit) for bit in bits]
    divisor = [int(bit) for bit in generator]

    for start in range(len(dividend) - len(divisor) + 1):
        if dividend[start] == 1:
            for offset, bit in enumerate(divisor):
                dividend[start + offset] ^= bit

    checksum_length = len(generator) - 1
    return "".join(str(bit) for bit in dividend[-checksum_length:])


def main():
    generator = input("Enter the generation polynomial: ").strip()
    if (
        len(generator) < 2
        or set(generator) - {"0", "1"}
        or not generator.startswith("1")
        or not generator.endswith("1")
    ):
        print("Enter a binary generator of at least two bits that starts and ends with 1.")
        return

    message = input("Enter the message: ").strip()
    if not message or set(message) - {"0", "1"}:
        print("Enter a message containing only 0s and 1s.")
        return

    padded = message + "0" * (len(generator) - 1)
    checksum = crc_remainder(padded, generator)
    transmitted = message + checksum

    print("\nMessage polynomial appended with zeros:", padded)
    print("Checksum (remainder):", checksum)
    print("Message with checksum appended:", transmitted)

    received = input("\nEnter the received message: ").strip()
    if len(received) != len(transmitted) or set(received) - {"0", "1"}:
        print(f"Enter a binary received message with exactly {len(transmitted)} bits.")
        return

    remainder = crc_remainder(received, generator)
    print("Receiver remainder:", remainder)
    if "1" in remainder:
        print("Error detected.")
    else:
        print("No error detected.")


if __name__ == "__main__":
    main()
