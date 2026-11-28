def crc_division(data, generator):
    data = list(data)
    gen_len = len(generator)

    for i in range(len(data) - gen_len + 1):
        if data[i] == '1':
            for j in range(gen_len):
                data[i + j] = '0' if data[i + j] == generator[j] else '1'

    return ''.join(data)


def main():
    generator = input("Enter the generation polynomial: ")
    message = input("Enter the message: ")

    gen_len = len(generator)
    msg_len = len(message)

    # Append zeros to the message
    temp = message + '0' * (gen_len - 1)

    print("\nMessage polynomial appended with zeros:")
    print(temp)

    # Perform CRC division
    result = crc_division(temp, generator)

    # Extract checksum (remainder)
    checksum = result[-(gen_len - 1):]

    print("Checksum (remainder):")
    print(checksum)

    # Append checksum to original message
    transmitted = message + checksum

    print("\nMessage with checksum appended:")
    print(transmitted)

    # Receiver side
    received = input("Enter the received message: ")

    # Perform CRC checking
    check_result = crc_division(received, generator)
    remainder = check_result[-(gen_len - 1):]

    if remainder == '0' * (gen_len - 1):
        print("Received polynomial is error-free")
    else:
        print("Received polynomial contains error")


if __name__ == "__main__":
    main()