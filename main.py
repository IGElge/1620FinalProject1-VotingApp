"""The main file for the application"""
from voting_window import *

def main():
    application = QApplication([])
    window = VotingWindow()
    window.show()
    application.exec()

if __name__ == '__main__':
    main()