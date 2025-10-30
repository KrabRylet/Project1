# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'red.ui'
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
from PySide6.QtWidgets import (QApplication, QDateEdit, QFrame, QGridLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_RedMerWindow(object):
    def setupUi(self, RedMerWindow):
        if not RedMerWindow.objectName():
            RedMerWindow.setObjectName(u"RedMerWindow")
        RedMerWindow.resize(520, 745)
        RedMerWindow.setMinimumSize(QSize(520, 745))
        RedMerWindow.setMaximumSize(QSize(520, 745))
        RedMerWindow.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #151515\n"
"            ")
        self.centralwidget = QWidget(RedMerWindow)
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
        self.last_nameR = QLineEdit(self.frame)
        self.last_nameR.setObjectName(u"last_nameR")
        self.last_nameR.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.last_nameR)

        self.first_nameR = QLineEdit(self.frame)
        self.first_nameR.setObjectName(u"first_nameR")
        self.first_nameR.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.first_nameR)

        self.middle_nameR = QLineEdit(self.frame)
        self.middle_nameR.setObjectName(u"middle_nameR")
        self.middle_nameR.setEnabled(True)
        self.middle_nameR.setMinimumSize(QSize(1677721, 0))
        self.middle_nameR.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.middle_nameR)

        self.categoryR = QLineEdit(self.frame)
        self.categoryR.setObjectName(u"categoryR")
        self.categoryR.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.categoryR)

        self.experienceR = QLineEdit(self.frame)
        self.experienceR.setObjectName(u"experienceR")
        self.experienceR.setMinimumSize(QSize(0, 0))
        self.experienceR.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.experienceR)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_2)

        self.date_of_birthR = QDateEdit(self.frame)
        self.date_of_birthR.setObjectName(u"date_of_birthR")
        self.date_of_birthR.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.date_of_birthR)


        self.verticalLayout_4.addLayout(self.verticalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(1, 1)

        self.verticalLayout.addLayout(self.verticalLayout_4)

        self.SaveDoctorR = QPushButton(self.frame)
        self.SaveDoctorR.setObjectName(u"SaveDoctorR")
        self.SaveDoctorR.setStyleSheet(u"\n"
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

        self.verticalLayout.addWidget(self.SaveDoctorR)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 10)
        self.verticalLayout.setStretch(2, 3)

        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        RedMerWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedMerWindow)

        QMetaObject.connectSlotsByName(RedMerWindow)
    # setupUi

    def retranslateUi(self, RedMerWindow):
        RedMerWindow.setWindowTitle(QCoreApplication.translate("RedMerWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RedMerWindow", u"<html><head/><body><p align=\"center\">\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0434\u0430\u043d\u043d\u044b\u0445 \u0432\u0440\u0430\u0447\u0430</p></body></html>", None))
        self.last_nameR.setText("")
        self.last_nameR.setPlaceholderText(QCoreApplication.translate("RedMerWindow", u" \u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        self.first_nameR.setText("")
        self.first_nameR.setPlaceholderText(QCoreApplication.translate("RedMerWindow", u" \u0418\u043c\u044f", None))
        self.middle_nameR.setInputMask("")
        self.middle_nameR.setText("")
        self.middle_nameR.setPlaceholderText(QCoreApplication.translate("RedMerWindow", u" \u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.categoryR.setText("")
        self.categoryR.setPlaceholderText(QCoreApplication.translate("RedMerWindow", u" \u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f", None))
        self.experienceR.setText("")
        self.experienceR.setPlaceholderText(QCoreApplication.translate("RedMerWindow", u" \u0421\u0442\u0430\u0436 \u0440\u0430\u0431\u043e\u0442\u044b", None))
        self.label_2.setText(QCoreApplication.translate("RedMerWindow", u"<html><head/><body><p><span style=\" font-size:14pt;\">\u0414\u0430\u0442\u0430 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f:</span></p></body></html>", None))
        self.SaveDoctorR.setText(QCoreApplication.translate("RedMerWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi

