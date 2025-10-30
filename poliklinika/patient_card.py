# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'patient_card.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QMainWindow, QPushButton,
    QSizePolicy, QTableView, QVBoxLayout, QWidget)

class Ui_Patient_card(object):
    def setupUi(self, Patient_card):
        if not Patient_card.objectName():
            Patient_card.setObjectName(u"Patient_card")
        Patient_card.resize(873, 764)
        Patient_card.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(Patient_card)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame_5 = QFrame(self.centralwidget)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setStyleSheet(u"background-color: #EEEEEE;\n"
"                                                border: 1px solid rgba(255,255,255,40);\n"
"                                                border-radius: 7px;\n"
"                                            ")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_5)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label = QLabel(self.frame_5)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_13.addWidget(self.label)

        self.name_patient = QLabel(self.frame_5)
        self.name_patient.setObjectName(u"name_patient")
        self.name_patient.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout_13.addWidget(self.name_patient)

        self.horizontalLayout_13.setStretch(1, 1)

        self.verticalLayout_9.addLayout(self.horizontalLayout_13)

        self.frame_9 = QFrame(self.frame_5)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"                                                                        ")
        self.frame_9.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_3 = QGridLayout(self.frame_9)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.VisitsBd = QTableView(self.frame_9)
        self.VisitsBd.setObjectName(u"VisitsBd")
        self.VisitsBd.setStyleSheet(u"            QTableView {\n"
"                background-color: #f0f0f0;\n"
"                gridline-color: #c0c0c0;\n"
"                font-size: 14px;\n"
"                color: black; /* \u0427\u0435\u0440\u043d\u044b\u0439 \u0446\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430 */\n"
"            }\n"
"            QTableView::item {\n"
"                padding: 5px;\n"
"                color: black; /* \u0427\u0435\u0440\u043d\u044b\u0439 \u0446\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430 \u0432 \u044f\u0447\u0435\u0439\u043a\u0430\u0445 */\n"
"            }\n"
"            QTableView::item:selected {\n"
"                background-color: #a0a0a0;\n"
"                color: white; /* \u0411\u0435\u043b\u044b\u0439 \u0446\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430 \u043f\u0440\u0438 \u0432\u044b\u0434\u0435\u043b\u0435\u043d\u0438\u0438 */\n"
"            }\n"
"            QHeaderView::section {\n"
"                background-color: #d0d0d0;\n"
"                padding: 5px;\n"
""
                        "                border: 1px solid #c0c0c0;\n"
"                font-size: 16px;\n"
"                font-weight: bold;\n"
"                color: black; /* \u0427\u0435\u0440\u043d\u044b\u0439 \u0446\u0432\u0435\u0442 \u0442\u0435\u043a\u0441\u0442\u0430 \u0432 \u0437\u0430\u0433\u043e\u043b\u043e\u0432\u043a\u0430\u0445 */\n"
"            }\n"
"            QTableView QTableCornerButton::section {\n"
"                background-color: #d0d0d0;\n"
"                border: 1px solid #c0c0c0;\n"
"            }")

        self.gridLayout_3.addWidget(self.VisitsBd, 1, 0, 1, 1)

        self.label_3 = QLabel(self.frame_9)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #EEEEEE;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.gridLayout_3.addWidget(self.label_3, 0, 0, 1, 1)


        self.verticalLayout_9.addWidget(self.frame_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.RegVisits = QPushButton(self.frame_5)
        self.RegVisits.setObjectName(u"RegVisits")
        self.RegVisits.setStyleSheet(u"\n"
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

        self.horizontalLayout_10.addWidget(self.RegVisits)

        self.RedVisits = QPushButton(self.frame_5)
        self.RedVisits.setObjectName(u"RedVisits")
        self.RedVisits.setStyleSheet(u"\n"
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

        self.horizontalLayout_10.addWidget(self.RedVisits)

        self.DelVisits = QPushButton(self.frame_5)
        self.DelVisits.setObjectName(u"DelVisits")
        self.DelVisits.setStyleSheet(u"\n"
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

        self.horizontalLayout_10.addWidget(self.DelVisits)


        self.verticalLayout_9.addLayout(self.horizontalLayout_10)

        self.verticalLayout_9.setStretch(1, 5)

        self.gridLayout.addWidget(self.frame_5, 0, 0, 1, 1)

        Patient_card.setCentralWidget(self.centralwidget)

        self.retranslateUi(Patient_card)

        QMetaObject.connectSlotsByName(Patient_card)
    # setupUi

    def retranslateUi(self, Patient_card):
        Patient_card.setWindowTitle(QCoreApplication.translate("Patient_card", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("Patient_card", u"\u041a\u0430\u0440\u0442\u043e\u0447\u043a\u0430 \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430:", None))
        self.name_patient.setText("")
        self.label_3.setText(QCoreApplication.translate("Patient_card", u"\u041f\u043e\u0441\u0435\u0449\u0435\u043d\u0438\u044f:", None))
        self.RegVisits.setText(QCoreApplication.translate("Patient_card", u"\u0420\u0435\u0433\u0438\u0441\u0442\u0440\u0430\u0446\u0438\u044f", None))
        self.RedVisits.setText(QCoreApplication.translate("Patient_card", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.DelVisits.setText(QCoreApplication.translate("Patient_card", u"\u0423\u0434\u0430\u043b\u0435\u043d\u0438\u0435", None))
    # retranslateUi

