# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(807, 529)

        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(180, 110, 47, 13))
        self.label.setText("Plain")

        self.label_3 = QtWidgets.QLabel(Dialog)
        self.label_3.setGeometry(QtCore.QRect(180, 200, 47, 13))
        self.label_3.setText("Key")

        self.label_2 = QtWidgets.QLabel(Dialog)
        self.label_2.setGeometry(QtCore.QRect(180, 280, 47, 13))
        self.label_2.setText("Cipher")

        self.textEdit = QtWidgets.QTextEdit(Dialog)
        self.textEdit.setGeometry(QtCore.QRect(250, 110, 281, 71))

        self.textEdit_2 = QtWidgets.QTextEdit(Dialog)
        self.textEdit_2.setGeometry(QtCore.QRect(250, 190, 281, 71))

        self.textEdit_3 = QtWidgets.QTextEdit(Dialog)
        self.textEdit_3.setGeometry(QtCore.QRect(250, 270, 281, 71))

        self.pushButton = QtWidgets.QPushButton(Dialog)
        self.pushButton.setGeometry(QtCore.QRect(200, 390, 75, 23))
        self.pushButton.setText("Encrypt")

        self.pushButton_2 = QtWidgets.QPushButton(Dialog)
        self.pushButton_2.setGeometry(QtCore.QRect(400, 390, 75, 23))
        self.pushButton_2.setText("Decrypt")

        # 🔥 CONNECT BUTTON
        self.pushButton.clicked.connect(self.encrypt_text)
        self.pushButton_2.clicked.connect(self.decrypt_text)

    # 🔐 ENCRYPT
    def encrypt_text(self):
        plain = self.textEdit.toPlainText()
        key = self.textEdit_2.toPlainText()

        if not key.isdigit():
            self.textEdit_3.setText("Key must be number")
            return

        key = int(key)
        result = ""

        for char in plain:
            if char.isalpha():
                shift = 65 if char.isupper() else 97
                result += chr((ord(char) - shift + key) % 26 + shift)
            else:
                result += char

        self.textEdit_3.setText(result)

    # 🔓 DECRYPT
    def decrypt_text(self):
        cipher = self.textEdit_3.toPlainText()
        key = self.textEdit_2.toPlainText()

        if not key.isdigit():
            self.textEdit.setText("Key must be number")
            return

        key = int(key)
        result = ""

        for char in cipher:
            if char.isalpha():
                shift = 65 if char.isupper() else 97
                result += chr((ord(char) - shift - key) % 26 + shift)
            else:
                result += char

        self.textEdit.setText(result)


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())