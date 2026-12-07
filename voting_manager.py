"""Manages voting and input validation"""
from vote_data import VoteData

class VotingManager:
    """Handles voter validation and candidate selection"""
    def __init__(self, vote_data: VoteData) -> None:
        """Initializes the voting manager"""
        self.__vote_data = vote_data

    def submit_vote(self, voter_id: str, candidate: str) -> None:
        """Validates the voter id and their vote"""
        if not voter_id:
            raise ValueError("Please enter your ID number.")

        if not voter_id.isdigit():
            raise ValueError("ID numbers must contain digits only.")

        if candidate not in ("Jane Doe", "John Smith"):
            raise ValueError("Please select a valid candidate.")

        if self.__vote_data.has_voted(voter_id):
            raise ValueError("Error: This ID has already voted.")

        self.__vote_data.save_vote(voter_id, candidate)
