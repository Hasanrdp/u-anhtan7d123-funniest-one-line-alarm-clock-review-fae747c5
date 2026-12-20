import hashlib
import os

LINE = (
    "Five stars for accuracy, zero for bedside manner: at 6:30 mine "
    "screams like a tiny nurse with a defibrillator and a grudge."
)


EXPECTED_SHA256 = "a7eb19820dcb9d2d22de39086bd376aad7257330759430deea484ecf9f0439bf"
EXPECTED_BYTES = 124


def main():
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
