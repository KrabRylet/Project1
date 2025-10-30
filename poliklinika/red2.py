# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'red2.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QTimeEdit, QVBoxLayout,
    QWidget)

class Ui_RedMerWindow2(object):
    def setupUi(self, RedMerWindow2):
        if not RedMerWindow2.objectName():
            RedMerWindow2.setObjectName(u"RedMerWindow2")
        RedMerWindow2.resize(520, 745)
        RedMerWindow2.setMinimumSize(QSize(520, 745))
        RedMerWindow2.setMaximumSize(QSize(520, 745))
        RedMerWindow2.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #151515\n"
"            ")
        self.centralwidget = QWidget(RedMerWindow2)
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
        self.doctor_id2R = QComboBox(self.frame)
        self.doctor_id2R.setObjectName(u"doctor_id2R")
        self.doctor_id2R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")
        self.doctor_id2R.setFrame(True)

        self.verticalLayout_5.addWidget(self.doctor_id2R)

        self.area_id2R = QComboBox(self.frame)
        self.area_id2R.setObjectName(u"area_id2R")
        self.area_id2R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.area_id2R)

        self.day_of_week2R = QComboBox(self.frame)
        self.day_of_week2R.addItem("")
        self.day_of_week2R.addItem("")
        self.day_of_week2R.addItem("")
        self.day_of_week2R.addItem("")
        self.day_of_week2R.addItem("")
        self.day_of_week2R.addItem("")
        self.day_of_week2R.addItem("")
        self.day_of_week2R.setObjectName(u"day_of_week2R")
        self.day_of_week2R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.day_of_week2R)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_2)

        self.start_time2R = QTimeEdit(self.frame)
        self.start_time2R.setObjectName(u"start_time2R")
        self.start_time2R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.start_time2R)

        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_3)

        self.end_time2R = QTimeEdit(self.frame)
        self.end_time2R.setObjectName(u"end_time2R")
        self.end_time2R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.end_time2R)

        self.cabinet_number2R = QLineEdit(self.frame)
        self.cabinet_number2R.setObjectName(u"cabinet_number2R")
        self.cabinet_number2R.setMinimumSize(QSize(0, 0))
        self.cabinet_number2R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.cabinet_number2R)


        self.verticalLayout_4.addLayout(self.verticalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(1, 1)

        self.verticalLayout.addLayout(self.verticalLayout_4)

        self.SaveDoctorSchedulesR = QPushButton(self.frame)
        self.SaveDoctorSchedulesR.setObjectName(u"SaveDoctorSchedulesR")
        self.SaveDoctorSchedulesR.setStyleSheet(u"\n"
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

        self.verticalLayout.addWidget(self.SaveDoctorSchedulesR)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(1, 10)
        self.verticalLayout.setStretch(2, 3)

        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        RedMerWindow2.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedMerWindow2)

        QMetaObject.connectSlotsByName(RedMerWindow2)
    # setupUi

    def retranslateUi(self, RedMerWindow2):
        RedMerWindow2.setWindowTitle(QCoreApplication.translate("RedMerWindow2", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("RedMerWindow2", u"<html><head/><body><p align=\"center\">\u0420\u0430\u0441\u043f\u0438\u0441\u0430\u043d\u0438\u0435 \u0432\u0440\u0430\u0447\u0435\u0439</p></body></html>", None))
        self.doctor_id2R.setPlaceholderText(QCoreApplication.translate("RedMerWindow2", u" \u0412\u0440\u0430\u0447", None))
        self.area_id2R.setPlaceholderText(QCoreApplication.translate("RedMerWindow2", u" \u0423\u0447\u0430\u0441\u0442\u043e\u043a", None))
        self.day_of_week2R.setItemText(0, QCoreApplication.translate("RedMerWindow2", u"\u041f\u043e\u043d\u0435\u0434\u0435\u043b\u044c\u043d\u0438\u043a", None))
        self.day_of_week2R.setItemText(1, QCoreApplication.translate("RedMerWindow2", u"\u0412\u0442\u043e\u0440\u043d\u0438\u043a", None))
        self.day_of_week2R.setItemText(2, QCoreApplication.translate("RedMerWindow2", u"\u0421\u0440\u0435\u0434\u0430", None))
        self.day_of_week2R.setItemText(3, QCoreApplication.translate("RedMerWindow2", u"\u0427\u0435\u0442\u0432\u0435\u0440\u0433", None))
        self.day_of_week2R.setItemText(4, QCoreApplication.translate("RedMerWindow2", u"\u041f\u044f\u0442\u043d\u0438\u0446\u0430", None))
        self.day_of_week2R.setItemText(5, QCoreApplication.translate("RedMerWindow2", u"\u0421\u0443\u0431\u0431\u043e\u0442\u0430", None))
        self.day_of_week2R.setItemText(6, QCoreApplication.translate("RedMerWindow2", u"\u0412\u043e\u0441\u043a\u0440\u0435\u0441\u0435\u043d\u044c\u0435", None))

        self.day_of_week2R.setPlaceholderText(QCoreApplication.translate("RedMerWindow2", u" \u0414\u0435\u043d\u044c \u043d\u0435\u0434\u0435\u043b\u0438", None))
        self.label_2.setText(QCoreApplication.translate("RedMerWindow2", u"   \u0412\u0440\u0435\u043c\u044f \u043d\u0430\u0447\u0430\u043b\u0430 \u043f\u0440\u0438\u0435\u043c\u0430:", None))
        self.label_3.setText(QCoreApplication.translate("RedMerWindow2", u"   \u0412\u0440\u0435\u043c\u044f \u043e\u043a\u043e\u043d\u0447\u0430\u043d\u0438\u044f \u043f\u0440\u0438\u0435\u043c\u0430:", None))
        self.cabinet_number2R.setText("")
        self.cabinet_number2R.setPlaceholderText(QCoreApplication.translate("RedMerWindow2", u" \u041d\u043e\u043c\u0435\u0440 \u043a\u0430\u0431\u0438\u043d\u0435\u0442\u0430", None))
        self.SaveDoctorSchedulesR.setText(QCoreApplication.translate("RedMerWindow2", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0438\u0437\u043c\u0435\u043d\u0435\u043d\u0438\u044f", None))
    # retranslateUi

