# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AutoTest.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGroupBox, QPushButton, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(724, 400)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(20, 29, 191, 141))
        self.btn_new_proj = QPushButton(self.groupBox)
        self.btn_new_proj.setObjectName(u"btn_new_proj")
        self.btn_new_proj.setGeometry(QRect(20, 20, 75, 23))
        self.btn_open_proj = QPushButton(self.groupBox)
        self.btn_open_proj.setObjectName(u"btn_open_proj")
        self.btn_open_proj.setGeometry(QRect(20, 45, 75, 23))
        self.btn_save_as_proj = QPushButton(self.groupBox)
        self.btn_save_as_proj.setObjectName(u"btn_save_as_proj")
        self.btn_save_as_proj.setGeometry(QRect(20, 95, 75, 23))
        self.btn_save_proj = QPushButton(self.groupBox)
        self.btn_save_proj.setObjectName(u"btn_save_proj")
        self.btn_save_proj.setGeometry(QRect(20, 70, 75, 23))
        self.btn_collect_save_proj = QPushButton(self.groupBox)
        self.btn_collect_save_proj.setObjectName(u"btn_collect_save_proj")
        self.btn_collect_save_proj.setGeometry(QRect(100, 20, 75, 23))
        self.btn_export_file = QPushButton(self.groupBox)
        self.btn_export_file.setObjectName(u"btn_export_file")
        self.btn_export_file.setGeometry(QRect(100, 45, 75, 23))
        self.groupBox_2 = QGroupBox(Form)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setGeometry(QRect(270, 30, 191, 141))
        self.pushButton_5 = QPushButton(self.groupBox_2)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setGeometry(QRect(20, 20, 75, 23))
        self.pushButton_6 = QPushButton(self.groupBox_2)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setGeometry(QRect(100, 60, 75, 23))
        self.pushButton_7 = QPushButton(self.groupBox_2)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setGeometry(QRect(100, 90, 75, 23))
        self.pushButton_17 = QPushButton(self.groupBox_2)
        self.pushButton_17.setObjectName(u"pushButton_17")
        self.pushButton_17.setGeometry(QRect(20, 100, 75, 20))
        self.pushButton_18 = QPushButton(self.groupBox_2)
        self.pushButton_18.setObjectName(u"pushButton_18")
        self.pushButton_18.setGeometry(QRect(20, 43, 75, 23))
        self.groupBox_3 = QGroupBox(Form)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setGeometry(QRect(510, 30, 191, 141))
        self.pushButton_8 = QPushButton(self.groupBox_3)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setGeometry(QRect(20, 20, 75, 23))
        self.pushButton_9 = QPushButton(self.groupBox_3)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setGeometry(QRect(20, 50, 75, 23))
        self.pushButton_10 = QPushButton(self.groupBox_3)
        self.pushButton_10.setObjectName(u"pushButton_10")
        self.pushButton_10.setGeometry(QRect(20, 80, 75, 23))
        self.groupBox_4 = QGroupBox(Form)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.groupBox_4.setGeometry(QRect(20, 210, 681, 101))
        self.pushButton_15 = QPushButton(self.groupBox_4)
        self.pushButton_15.setObjectName(u"pushButton_15")
        self.pushButton_15.setGeometry(QRect(414, 26, 75, 23))
        self.pushButton_12 = QPushButton(self.groupBox_4)
        self.pushButton_12.setObjectName(u"pushButton_12")
        self.pushButton_12.setGeometry(QRect(114, 26, 75, 23))
        self.pushButton_14 = QPushButton(self.groupBox_4)
        self.pushButton_14.setObjectName(u"pushButton_14")
        self.pushButton_14.setGeometry(QRect(314, 26, 75, 23))
        self.pushButton_11 = QPushButton(self.groupBox_4)
        self.pushButton_11.setObjectName(u"pushButton_11")
        self.pushButton_11.setGeometry(QRect(14, 26, 75, 23))
        self.pushButton_13 = QPushButton(self.groupBox_4)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setGeometry(QRect(214, 26, 75, 23))
        self.pushButton_16 = QPushButton(self.groupBox_4)
        self.pushButton_16.setObjectName(u"pushButton_16")
        self.pushButton_16.setGeometry(QRect(519, 26, 75, 23))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u6587\u4ef6", None))
        self.btn_new_proj.setText(QCoreApplication.translate("Form", u"\u65b0\u5efa\u9879\u76ee", None))
        self.btn_open_proj.setText(QCoreApplication.translate("Form", u"\u6253\u5f00\u9879\u76ee", None))
        self.btn_save_as_proj.setText(QCoreApplication.translate("Form", u"\u53e6\u5b58\u9879\u76ee", None))
        self.btn_save_proj.setText(QCoreApplication.translate("Form", u"\u5b58\u50a8\u9879\u76ee", None))
        self.btn_collect_save_proj.setText(QCoreApplication.translate("Form", u"\u6536\u96c6\u5e76\u4fdd\u5b58", None))
        self.btn_export_file.setText(QCoreApplication.translate("Form", u"\u5bfc\u51fa\u6587\u4ef6", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Form", u"\u7f16\u8f91", None))
        self.pushButton_5.setText(QCoreApplication.translate("Form", u"\u64a4\u9500", None))
        self.pushButton_6.setText(QCoreApplication.translate("Form", u"\u5faa\u73af\u6bb5", None))
        self.pushButton_7.setText(QCoreApplication.translate("Form", u"\u865a\u62df\u952e\u76d8", None))
        self.pushButton_17.setText(QCoreApplication.translate("Form", u"\u5168\u9009", None))
        self.pushButton_18.setText(QCoreApplication.translate("Form", u"\u53cd\u64a4\u9500", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("Form", u"\u89c6\u56fe", None))
        self.pushButton_8.setText(QCoreApplication.translate("Form", u"\u65b0\u5efa\u9879\u76ee", None))
        self.pushButton_9.setText(QCoreApplication.translate("Form", u"\u6253\u5f00\u9879\u76ee", None))
        self.pushButton_10.setText(QCoreApplication.translate("Form", u"\u53e6\u5b58\u9879\u76ee", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("Form", u"\u4e00\u952e\u6267\u884c", None))
        self.pushButton_15.setText(QCoreApplication.translate("Form", u"\u9884\u8bbe5", None))
        self.pushButton_12.setText(QCoreApplication.translate("Form", u"\u9884\u8bbe2", None))
        self.pushButton_14.setText(QCoreApplication.translate("Form", u"\u9884\u8bbe4", None))
        self.pushButton_11.setText(QCoreApplication.translate("Form", u"\u9884\u8bbe1", None))
        self.pushButton_13.setText(QCoreApplication.translate("Form", u"\u9884\u8bbe3", None))
        self.pushButton_16.setText(QCoreApplication.translate("Form", u"\u9884\u8bbe6", None))
    # retranslateUi

