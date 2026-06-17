import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ecc import Ui_MainWindow
from cipher.ecc import ECCCipher


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ecc = ECCCipher()

        self.ui.btn_gen_keys.clicked.connect(self.generate_keys)
        self.ui.btn_sign.clicked.connect(self.sign_message)

        # Vì nút Verify của bạn đang tên là pushButton_3
        self.ui.pushButton_3.clicked.connect(self.verify_signature)

    def generate_keys(self):
        self.ecc.generate_keys()
        QMessageBox.information(self, "Thông báo", "Tạo khóa thành công!")

    def sign_message(self):
        message = self.ui.txt_info.toPlainText()

        if message == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Information!")
            return

        signature = self.ecc.sign(message)
        self.ui.txt_signature.setPlainText(signature)

    def verify_signature(self):
        message = self.ui.txt_info.toPlainText()
        signature = self.ui.txt_signature.toPlainText()

        if message == "" or signature == "":
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đủ Information và Signature!")
            return

        result = self.ecc.verify(message, signature)

        if result:
            QMessageBox.information(self, "Kết quả", "Chữ ký hợp lệ!")
        else:
            QMessageBox.warning(self, "Kết quả", "Chữ ký không hợp lệ!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())