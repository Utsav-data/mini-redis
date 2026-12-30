def encode_simple_string(text):
    return f"+{text}\r\n".encode("utf-8")

def encode_error(msg):
    # TODO: "-ERR <msg>\r\n" ko utf-8 bytes mein return karo
    return f"-ERR {msg}\r\n".encode("utf-8")

def encode_integer(num):
    # TODO: ":<num>\r\n" ko utf-8 bytes mein return karo
    return f":{num}\r\n".encode("utf-8")

def encode_bulk_string(text):
    # TODO: agar text is None toh b"$-1\r\n" return karo
    # warna "$<length>\r\n<text>\r\n" ko utf-8 bytes mein return karo
    if text is None:
        return b"$-1\r\n"
    return f"${len(text)}\r\n{text}\r\n".encode("utf-8")

def parse_resp(raw_bytes):
    """
    Example input:
    b"*3\r\n$3\r\nSET\r\n$3\r\nbio\r\n$13\r\nI love Python\r\n"
    Expected output:
    ["SET", "bio", "I love Python"]
    """
    lines = raw_bytes.decode("utf-8").split("\r\n")
    # TODO:
    # 1. Check karo lines[0] "*" se start hota hai (array count = int(lines[0][1:]))
    # 2. Loop chalao aur har "$<len>" line ke baad wali line ko result list mein append karo
    # 3. Result list return karo
    if not lines[0].startswith("*"):
        raise ValueError("Invalid RESP array format")
    array_count = int(lines[0][1:])
    result = []
    i = 1
    for _ in range(array_count):
        if not lines[i].startswith("$"):
            raise ValueError("Invalid RESP bulk string format")
        length = int(lines[i][1:])
        result.append(lines[i + 1])
        i += 2
    return result


# --- Apna khud ka mini test suite ---
if __name__ == "__main__":
    assert encode_simple_string("OK") == b"+OK\r\n"
    assert encode_error("wrong args") == b"-ERR wrong args\r\n"
    assert encode_integer(1) == b":1\r\n"
    assert encode_bulk_string("Utsav") == b"$5\r\nUtsav\r\n"
    assert encode_bulk_string(None) == b"$-1\r\n"

    sample = b"*3\r\n$3\r\nSET\r\n$3\r\nbio\r\n$13\r\nI love Python\r\n"
    assert parse_resp(sample) == ["SET", "bio", "I love Python"]
    print("All RESP2 tests passed!")