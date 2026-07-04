import argparse
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from services import datastore_service as ds
from services import storage_service as storage


PASSWORDS = [
    "012345",
    "123456",
    "234567",
    "345678",
    "456789",
    "567890",
    "678901",
    "789012",
    "890123",
    "901234",
]


def main():
    parser = argparse.ArgumentParser(description="Seed Task 1 default users and digit images.")
    parser.add_argument("--student-id", required=True, help="Base RMIT student ID, for example s3123456")
    parser.add_argument("--name", required=True, help='Student name, for example "Firstname Lastname"')
    args = parser.parse_args()

    digits_dir = Path(__file__).resolve().parents[1] / "seed" / "default_digits"

    for digit in range(10):
        image_path = digits_dir / f"{digit}.svg"
        object_name = f"default-users/{digit}.svg"
        storage.upload_local_file(str(image_path), object_name)

        user_id = f"{args.student_id}{digit}"
        user_name = f"{args.name}{digit}"
        if ds.get_user(user_id):
            print(f"Skipping existing user {user_id}")
            continue

        ds.create_user(user_id, user_name, PASSWORDS[digit], object_name)
        print(f"Created {user_id} / {user_name}")


if __name__ == "__main__":
    main()
