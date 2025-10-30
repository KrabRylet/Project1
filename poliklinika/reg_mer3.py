# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'reg_mer3.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QGridLayout, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_RegMerWindow3(object):
    def setupUi(self, RegMerWindow3):
        if not RegMerWindow3.objectName():
            RegMerWindow3.setObjectName(u"RegMerWindow3")
        RegMerWindow3.resize(520, 745)
        RegMerWindow3.setMinimumSize(QSize(520, 745))
        RegMerWindow3.setMaximumSize(QSize(520, 745))
        RegMerWindow3.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #151515\n"
"            ")
        self.centralwidget = QWidget(RegMerWindow3)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setStyleSheet(u"background-color: #EEEEEE;\n"
"                                                        border: 1px solid rgba(255,255,255,40);\n"
"                                                        border-radius: 7px;\n"
"                                                    ")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout.addWidget(self.label)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.last_name3 = QLineEdit(self.frame)
        self.last_name3.setObjectName(u"last_name3")
        self.last_name3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.last_name3)

        self.first_name3 = QLineEdit(self.frame)
        self.first_name3.setObjectName(u"first_name3")
        self.first_name3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.first_name3)

        self.middle_name3 = QLineEdit(self.frame)
        self.middle_name3.setObjectName(u"middle_name3")
        self.middle_name3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.middle_name3)

        self.gender3 = QComboBox(self.frame)
        self.gender3.addItem("")
        self.gender3.addItem("")
        self.gender3.addItem("")
        self.gender3.setObjectName(u"gender3")
        self.gender3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.gender3)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_2)

        self.date_of_birth3 = QDateEdit(self.frame)
        self.date_of_birth3.setObjectName(u"date_of_birth3")
        self.date_of_birth3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.date_of_birth3)

        self.address3 = QLineEdit(self.frame)
        self.address3.setObjectName(u"address3")
        self.address3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.address3)

        self.insurance_policy_number3 = QLineEdit(self.frame)
        self.insurance_policy_number3.setObjectName(u"insurance_policy_number3")
        self.insurance_policy_number3.setMinimumSize(QSize(0, 0))
        self.insurance_policy_number3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.insurance_policy_number3)

        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_3)

        self.registration_date3 = QDateEdit(self.frame)
        self.registration_date3.setObjectName(u"registration_date3")
        self.registration_date3.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.registration_date3)


        self.verticalLayout_4.addLayout(self.verticalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(1, 1)

        self.verticalLayout.addLayout(self.verticalLayout_4)

        self.SavePatients3 = QPushButton(self.frame)
        self.SavePatients3.setObjectName(u"SavePatients3")
        self.SavePatients3.setStyleSheet(u"\n"
"                                                                                                QPushButton{\n"
"                                                                                                color: rgb(255, 255,\n"
"                                                                                                255);\n"
"                                                                                                background-color:#C73659;\n"
"                                                                                                border: 1px solid\n"
"                                                                                                rgba(255,255,255,40);\n"
"                                                                                                border-radius:7px;\n"
"                                                                                                width: 230;\n"
"                                                                                   "
                        "             height: 50;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:hover{\n"
"                                                                                                background-color:\n"
"                                                                                                #A91D3A;\n"
"                                                                                                }\n"
"                                                                                                QPushButton:pressed{\n"
"                                                                                                background-color:#C73659;\n"
"                                                                                                }\n"
"                                                                                            ")

        self.verticalLayout.addWidget(self.SavePatients3)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 10)
        self.verticalLayout.setStretch(2, 3)

        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        RegMerWindow3.setCentralWidget(self.centralwidget)

        self.retranslateUi(RegMerWindow3)

        QMetaObject.connectSlotsByName(RegMerWindow3)
    # setupUi

    def retranslateUi(self, RegMerWindow3):
        RegMerWindow3.setWindowTitle(QCoreApplication.translate("RegMerWindow3", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RegMerWindow3", u"<html><head/><body><p align=\"center\">\u041f\u0430\u0446\u0438\u0435\u043d\u0442</p></body></html>", None))
        self.last_name3.setPlaceholderText(QCoreApplication.translate("RegMerWindow3", u"\u0444\u0430\u043c\u0438\u043b\u0438\u044f \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.first_name3.setPlaceholderText(QCoreApplication.translate("RegMerWindow3", u"\u0438\u043c\u044f \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.middle_name3.setPlaceholderText(QCoreApplication.translate("RegMerWindow3", u"\u043e\u0442\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.gender3.setItemText(0, QCoreApplication.translate("RegMerWindow3", u"\u043c\u0443\u0436.", None))
        self.gender3.setItemText(1, QCoreApplication.translate("RegMerWindow3", u"\u0436\u0435\u043d.", None))
        self.gender3.setItemText(2, QCoreApplication.translate("RegMerWindow3", u"\u0434\u0440\u0443\u0433\u043e\u0435", None))

        self.gender3.setPlaceholderText(QCoreApplication.translate("RegMerWindow3", u"\u043f\u043e\u043b \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.label_2.setText(QCoreApplication.translate("RegMerWindow3", u"\u0434\u0430\u0442\u0430 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:", None))
        self.address3.setPlaceholderText(QCoreApplication.translate("RegMerWindow3", u"\u0434\u043e\u043c\u0430\u0448\u043d\u0438\u0439 \u0430\u0434\u0440\u0435\u0441 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.insurance_policy_number3.setText("")
        self.insurance_policy_number3.setPlaceholderText(QCoreApplication.translate("RegMerWindow3", u"\u043d\u043e\u043c\u0435\u0440 \u0441\u0442\u0440\u0430\u0445\u043e\u0432\u043e\u0433\u043e \u043f\u043e\u043b\u0438\u0441\u0430", None))
        self.label_3.setText(QCoreApplication.translate("RegMerWindow3", u"\u0434\u0430\u0442\u0430 \u0440\u0435\u0433\u0438\u0441\u0442\u0440\u0430\u0446\u0438\u0438 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:", None))
        self.SavePatients3.setText(QCoreApplication.translate("RegMerWindow3", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi

