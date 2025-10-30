# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'red3.ui'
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

class Ui_RedMerWindow3(object):
    def setupUi(self, RedMerWindow3):
        if not RedMerWindow3.objectName():
            RedMerWindow3.setObjectName(u"RedMerWindow3")
        RedMerWindow3.resize(520, 745)
        RedMerWindow3.setMinimumSize(QSize(520, 745))
        RedMerWindow3.setMaximumSize(QSize(520, 745))
        RedMerWindow3.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #151515\n"
"            ")
        self.centralwidget = QWidget(RedMerWindow3)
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
        self.last_name3R = QLineEdit(self.frame)
        self.last_name3R.setObjectName(u"last_name3R")
        self.last_name3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.last_name3R)

        self.first_name3R = QLineEdit(self.frame)
        self.first_name3R.setObjectName(u"first_name3R")
        self.first_name3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.first_name3R)

        self.middle_name3R = QLineEdit(self.frame)
        self.middle_name3R.setObjectName(u"middle_name3R")
        self.middle_name3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.middle_name3R)

        self.gender3R = QComboBox(self.frame)
        self.gender3R.addItem("")
        self.gender3R.addItem("")
        self.gender3R.addItem("")
        self.gender3R.setObjectName(u"gender3R")
        self.gender3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.gender3R)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_2)

        self.date_of_birth3R = QDateEdit(self.frame)
        self.date_of_birth3R.setObjectName(u"date_of_birth3R")
        self.date_of_birth3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.date_of_birth3R)

        self.address3R = QLineEdit(self.frame)
        self.address3R.setObjectName(u"address3R")
        self.address3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.address3R)

        self.insurance_policy_number3R = QLineEdit(self.frame)
        self.insurance_policy_number3R.setObjectName(u"insurance_policy_number3R")
        self.insurance_policy_number3R.setMinimumSize(QSize(0, 0))
        self.insurance_policy_number3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.insurance_policy_number3R)

        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_3)

        self.registration_date3R = QDateEdit(self.frame)
        self.registration_date3R.setObjectName(u"registration_date3R")
        self.registration_date3R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.registration_date3R)


        self.verticalLayout_4.addLayout(self.verticalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(1, 1)

        self.verticalLayout.addLayout(self.verticalLayout_4)

        self.SavePatients3R = QPushButton(self.frame)
        self.SavePatients3R.setObjectName(u"SavePatients3R")
        self.SavePatients3R.setStyleSheet(u"\n"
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

        self.verticalLayout.addWidget(self.SavePatients3R)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 10)
        self.verticalLayout.setStretch(2, 3)

        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        RedMerWindow3.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedMerWindow3)

        QMetaObject.connectSlotsByName(RedMerWindow3)
    # setupUi

    def retranslateUi(self, RedMerWindow3):
        RedMerWindow3.setWindowTitle(QCoreApplication.translate("RedMerWindow3", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RedMerWindow3", u"<html><head/><body><p align=\"center\">\u041f\u0430\u0446\u0438\u0435\u043d\u0442</p></body></html>", None))
        self.last_name3R.setPlaceholderText(QCoreApplication.translate("RedMerWindow3", u"\u0444\u0430\u043c\u0438\u043b\u0438\u044f \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.first_name3R.setPlaceholderText(QCoreApplication.translate("RedMerWindow3", u"\u0438\u043c\u044f \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.middle_name3R.setPlaceholderText(QCoreApplication.translate("RedMerWindow3", u"\u043e\u0442\u0447\u0435\u0441\u0442\u0432\u043e \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.gender3R.setItemText(0, QCoreApplication.translate("RedMerWindow3", u"\u043c\u0443\u0436.", None))
        self.gender3R.setItemText(1, QCoreApplication.translate("RedMerWindow3", u"\u0436\u0435\u043d.", None))
        self.gender3R.setItemText(2, QCoreApplication.translate("RedMerWindow3", u"\u0434\u0440\u0443\u0433\u043e\u0435", None))

        self.gender3R.setPlaceholderText(QCoreApplication.translate("RedMerWindow3", u"\u043f\u043e\u043b \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.label_2.setText(QCoreApplication.translate("RedMerWindow3", u"\u0434\u0430\u0442\u0430 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:", None))
        self.address3R.setPlaceholderText(QCoreApplication.translate("RedMerWindow3", u"\u0434\u043e\u043c\u0430\u0448\u043d\u0438\u0439 \u0430\u0434\u0440\u0435\u0441 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.insurance_policy_number3R.setText("")
        self.insurance_policy_number3R.setPlaceholderText(QCoreApplication.translate("RedMerWindow3", u"\u043d\u043e\u043c\u0435\u0440 \u0441\u0442\u0440\u0430\u0445\u043e\u0432\u043e\u0433\u043e \u043f\u043e\u043b\u0438\u0441\u0430", None))
        self.label_3.setText(QCoreApplication.translate("RedMerWindow3", u"\u0434\u0430\u0442\u0430 \u0440\u0435\u0433\u0438\u0441\u0442\u0440\u0430\u0446\u0438\u0438 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:", None))
        self.SavePatients3R.setText(QCoreApplication.translate("RedMerWindow3", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi

