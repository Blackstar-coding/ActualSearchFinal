import csv
import os
from PyQt6.QtWidgets import *
from search import *

class Logic(QMainWindow, Ui_MainWindow):
    """
    A class that contains the methods and details that make the GUI function.
    """
    def __init__(self) -> None:
        """
        Initializes the self variables needed and connects the button to the submit function.
        """
        super().__init__()
        self.setupUi(self)

        self.submitButton.clicked.connect(self.submit)

    def input_testing(self) -> list[str] | None:
        """
        Method to test and read the input given
        :return: list[str] | None: Returns none if validation fails and a list of words if it works
        """
        input_file = self.input.text()
        input_file = input_file.strip().lower()
        if not os.path.exists(input_file):
            self.label.setText("Input file not found")
            return None

        input_data = []
        try:
            with open(input_file, 'r', newline='') as file:
                reader = csv.reader(file)

                for word in reader:
                    input_data.extend(word)
        except:
            self.label.setText("Incorrect file format for input")
            return None

        return input_data

    def word_search(self, input_data) -> list[str] | None:
        """
        Method to search for a word in the input
        :param input_data: A list of words from the input
        :return: list[str] | None: Returns none if the input is empty and a list of the found words if it works
        """
        search_word = self.word_input.text()
        search_word = search_word.strip()
        if search_word == "":
            self.label.setText("Search word is empty")
            return None

        output_data = []
        for index, word in enumerate(input_data):
            if word == search_word:
                words = []
                placement = index
                placement -= 3
                for i in range(3):
                    if placement >= 0:
                        words.append(input_data[placement])
                    placement += 1

                words.append(word)
                placement += 1
                for i in range(3):
                    if placement <= len(input_data) - 1:
                        if input_data[placement] != "":
                            words.append(input_data[placement])
                    placement += 1

                result = " ".join(words)
                output_data.append(result)

        return output_data

    def output(self, output_data) -> None:
        """
        Method to create and output csv file with the results
        :param output_data: A list of words to be output into a csv file
        """
        output_file = self.output_name_input.text()
        output_file = output_file.strip().lower()
        with open(output_file, 'w', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Results"])

            for found in output_data:
                writer.writerow([found])

        self.label.setText("Output file created")

    def submit(self) -> None:
        """
        Method to run the input_testing, word_search, and output functions once the button is clicked.
        """
        input_data = self.input_testing()
        if input_data == None:
            return

        output_data = self.word_search(input_data)
        if output_data == None:
            return

        self.output(output_data)