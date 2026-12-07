"""Controls the voting application GUI"""
from PyQt6.QtWidgets import QMainWindow, QApplication
from votingmenu import Ui_MainWindow
from voting_manager import VotingManager
from vote_data import VoteData


class VotingWindow(QMainWindow, Ui_MainWindow):
    """The main window for the voting application"""
    def __init__(self) -> None:
        """Initializes the voting window and connects buttons"""
        super().__init__()

        self.setupUi(self)
        self.vote_data = VoteData()
        self.voting_manager = VotingManager(self.vote_data)
        self.pushButton.clicked.connect(self.submit_vote)
        self.update_results()

    def submit_vote(self) -> None:
        """Validate and submit the selected candidate's vote"""
        voter_id = self.lineEdit.text().strip()

        if not voter_id:
            self.show_status("Please enter your ID number.", False)
            return
        if not voter_id.isdigit():
            self.show_status("ID numbers must contain digits only.", False)
            return
        if self.radioButton.isChecked():
            candidate = "Jane Doe"
        elif self.radioButton_2.isChecked():
            candidate = "John Smith"
        else:
            self.show_status("Please select a candidate.", False)
            return
        try:
            self.voting_manager.submit_vote(voter_id, candidate)
            self.update_results()
            self.show_status(f"Success! Your vote for {candidate} was recorded.",True)
            self.lineEdit.clear()

            # Clear radio buttons
            self.radioButton.setAutoExclusive(False)
            self.radioButton_2.setAutoExclusive(False)
            self.radioButton.setChecked(False)
            self.radioButton_2.setChecked(False)
            self.radioButton.setAutoExclusive(True)
            self.radioButton_2.setAutoExclusive(True)

        except ValueError as error:
            self.show_status(str(error), False)

        except OSError:
            self.show_status("Error: Unable to save your vote. Please try again.",False)

    def update_results(self) -> None:
        """Update the vote tally"""
        results = self.vote_data.get_results()
        self.label_6.setText(str(results["Jane Doe"]))
        self.voteCount2.setText(str(results["John Smith"]))

    def show_status(self, message: str, success: bool) -> None:
        """Display a colored status message for success or failure"""
        self.statusLabel.setText(message)
        if success:
            self.statusLabel.setStyleSheet("color: green;")
        else:
            self.statusLabel.setStyleSheet("color: red;")
