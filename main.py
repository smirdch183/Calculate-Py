from PySide6.QtWidgets import QApplication, QMainWindow
from operator import add, sub, mul, truediv
# from typing import Union, Optional
# from PySide6.QtGui import QFontDatabase
from design import Ui_MainWindow
import sys

operations = {
        '+': add,
        '-': sub,
        '*': mul,
        '/': truediv
    }

class Calculator(QMainWindow):
    # QFontDatabase.addApplicationFont("fonts/Rubik-Regular.ttf")

    def __init__(self):
        super(Calculator, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_0.clicked.connect(self.add_digit)
        self.ui.btn_1.clicked.connect(self.add_digit)
        self.ui.btn_2.clicked.connect(self.add_digit)
        self.ui.btn_3.clicked.connect(self.add_digit)
        self.ui.btn_4.clicked.connect(self.add_digit)
        self.ui.btn_5.clicked.connect(self.add_digit)
        self.ui.btn_6.clicked.connect(self.add_digit)
        self.ui.btn_7.clicked.connect(self.add_digit)
        self.ui.btn_8.clicked.connect(self.add_digit)
        self.ui.btn_9.clicked.connect(self.add_digit)
        self.ui.btn_clear.clicked.connect(self.clear_all)
        self.ui.btn_ce.clicked.connect(self.clear_entry)
        self.ui.btn_dot.clicked.connect(self.add_dot)
        self.ui.btn_add.clicked.connect(self.math_operation)
        self.ui.btn_multiply.clicked.connect(self.math_operation)
        self.ui.btn_subtract.clicked.connect(self.math_operation)
        self.ui.btn_divide.clicked.connect(self.math_operation)
        self.ui.btn_enter.clicked.connect(self.calculate)
        self.ui.btn_backspace.clicked.connect(self.backspace)

    def add_digit(self):
        btn = self.sender()
        digit_buttons = ('btn_0', 'btn_1', 'btn_2', 'btn_3', 'btn_4',
                        'btn_5', 'btn_6', 'btn_7', 'btn_8', 'btn_9')
        if btn.objectName() in digit_buttons:
            if self.ui.conclusion.text() == '0':
                self.ui.conclusion.setText(btn.text())
            else:
                self.ui.conclusion.setText(self.ui.conclusion.text() + btn.text())
    
    def clear_all(self):
        self.ui.conclusion.setText('0')
        self.ui.label.clear()
    
    def clear_entry(self):
        self.ui.conclusion.setText('0')

    def add_dot(self):
        if '.' not in self.ui.conclusion.text():
            self.ui.conclusion.setText(self.ui.conclusion.text() + '.')
    
    def add_temp(self) -> None:
        btn = self.sender()
        entry = self.remove_trailing_zeros(self.ui.conclusion.text())
        if not self.ui.label.text() or self.get_math_sign() == '=':
            self.ui.label.setText(entry + f' {btn.text()} ')
            self.ui.conclusion.setText('0')

    @staticmethod
    def remove_trailing_zeros(num: str) -> str:
        n = str(float(num))
        return n[:-2] if n[-2:] == '.0' else n

    def get_entry_num(self) -> int | float:
        entry = self.ui.conclusion.text().strip('.')
        return float(entry) if '.' in entry else int(entry)
    
    def get_temp_num(self) -> int | float | None:
        if self.ui.label.text():
            temp = self.ui.label.text().strip('.').split()[0]
            return float(temp) if '.' in temp else int(temp)
        return None
        
    def get_math_sign(self) -> str | None:
        if self.ui.label.text():
            return self.ui.label.text().strip('.').split()[-1]
        return None
    
    def calculate(self) -> str | None:
        entry = self.ui.conclusion.text()
        temp = self.ui.label.text()
        if temp:
            result = self.remove_trailing_zeros(str(operations[self.get_math_sign()](self.get_temp_num(), self.get_entry_num())))
            self.ui.label.setText(temp + self.remove_trailing_zeros(entry) + ' =')
            self.ui.conclusion.setText(result)
            return result
    
    def math_operation(self) -> None:
        temp = self.ui.label.text()
        btn = self.sender()
        if not temp:
            self.add_temp()
        else:
            if self.get_math_sign() != btn.text():
                if self.get_math_sign() == '=':
                    self.add_temp()
                else:
                    self.ui.label.setText(temp[:-2] + f'{btn.text()} ')
            else:
                self.ui.label.setText(self.calculate() + f' {btn.text()} ')
    
    def backspace(self):
        entry = self.ui.conclusion.text()
        if len(entry) != 1:
            self.ui.conclusion.setText(entry[:-1])
        else:
            self.ui.conclusion.setText('0')

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = Calculator()
    window.show()

    sys.exit(app.exec())  