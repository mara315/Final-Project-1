# Used AI to get starter code for the submit_vote and display_results functions.
import csv
import os.path
import sys

from PyQt6.QtWidgets import QApplication
from PyQt6.QtWidgets import QWidget

from gui import Ui_Form

from logic import Voting

class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.manager = Voting()

        self.ui.btnSubmit.clicked.connect(self.submit_vote)

        self.display_results()

    def submit_vote(self):
        try:
            voter_id = self.ui.txtID.text().strip()

            if not self.manager.validate_id(voter_id):
                self.ui.lblErrorMessage.setText('Enter valid ID')

                self.ui.lblErrorMessage.setStyleSheet('color: red')

                return

            if self.ui.radJessica.isChecked():
                candidate = 'Jessica'

            elif self.ui.radLauren.isChecked():
                candidate = 'Lauren'

            elif self.ui.radKwasi.isChecked():
                candidate = 'Kwasi'

            else:
                self.ui.lblErrorMessage.setText('Select a candidate')
                self.ui.lblErrorMessage.setStyleSheet('color: red')

                return

            self.manager.save_vote(voter_id, candidate)

            self.ui.lblErrorMessage.setText('Voter Submitted')
            self.ui.lblErrorMessage.setStyleSheet('color: green')

            self.display_results()

        except:
            self.ui.lblErrorMessage.setText('Error processing vote')
            self.ui.lblErrorMessage.setStyleSheet('color: red')

    def display_results(self):
        results = self.manager.get_results()

        total_votes = sum(results.values())

        self.ui.lblErrorMessage.setText(
            f'Results\n\n'
            f'Jessica: {results["Jessica"]}\n'
            f'Lauren: {results["Lauren"]}\n'
            f'Kwasi: {results["Kwasi"]}\n'
            f'Total Votes: {total_votes}'
        )

app = QApplication(sys.argv)

window = Window()

window.setWindowTitle('Voting Application')
window.show()

sys.exit(app.exec())

