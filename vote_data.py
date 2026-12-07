"""Handles storage and retrieval of voting records."""
import csv
from pathlib import Path

class VoteData:
    """Manages voter information using a CSV file"""
    def __init__(self) -> None:
        """Creates the CSV storage file"""
        self.__file_path = Path(__file__).with_name("votes.csv")

        if not self.__file_path.exists():
            try:
                with self.__file_path.open("w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(["ID Number", "Candidate"])

            except OSError as error:
                raise OSError("Unable to create voting file.") from error

    def has_voted(self, voter_id: str) -> bool:
        """Check whether an ID number already exists in the CSV"""
        try:
            with self.__file_path.open("r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    if row["ID Number"] == voter_id:
                        return True

            return False

        except (OSError, KeyError, csv.Error) as error:
            raise OSError("Unable to check voting records.") from error

    def save_vote(self, voter_id: str, candidate: str) -> None:
        """Save a voter's ID and candidate choice"""
        try:
            with self.__file_path.open("a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([voter_id, candidate])

        except OSError as error:
            raise OSError("Unable to save voting record.") from error

    def get_results(self) -> dict[str, int]:
        """Calculate the total votes for each candidate"""
        results = {
            "Jane Doe": 0,
            "John Smith": 0}

        try:
            with self.__file_path.open("r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    candidate = row["Candidate"]

                    if candidate not in results:
                        raise ValueError("Invalid candidate in CSV file.")

                    results[candidate] += 1

            return results

        except (OSError, KeyError, csv.Error) as error:
            raise OSError("Unable to read voting results.") from error
