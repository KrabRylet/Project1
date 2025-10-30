# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'reg_mer4.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_RegMerWindow4(object):
    def setupUi(self, RegMerWindow4):
        if not RegMerWindow4.objectName():
            RegMerWindow4.setObjectName(u"RegMerWindow4")
        RegMerWindow4.resize(520, 745)
        RegMerWindow4.setMinimumSize(QSize(520, 745))
        RegMerWindow4.setMaximumSize(QSize(520, 745))
        RegMerWindow4.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #151515\n"
"            ")
        self.centralwidget = QWidget(RegMerWindow4)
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
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_4 = QLabel(self.frame)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout.addWidget(self.label_4)

        self.name_patients4 = QLabel(self.frame)
        self.name_patients4.setObjectName(u"name_patients4")
        self.name_patients4.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 20pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.horizontalLayout.addWidget(self.name_patients4)

        self.horizontalLayout.setStretch(1, 1)

        self.verticalLayout.addLayout(self.horizontalLayout)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.doctor_id4 = QComboBox(self.frame)
        self.doctor_id4.setObjectName(u"doctor_id4")
        self.doctor_id4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.doctor_id4)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_2)

        self.visit_date4 = QDateEdit(self.frame)
        self.visit_date4.setObjectName(u"visit_date4")
        self.visit_date4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.visit_date4)

        self.complaints4 = QLineEdit(self.frame)
        self.complaints4.setObjectName(u"complaints4")
        self.complaints4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.complaints4)

        self.preliminary_diagnosis4 = QLineEdit(self.frame)
        self.preliminary_diagnosis4.setObjectName(u"preliminary_diagnosis4")
        self.preliminary_diagnosis4.setMinimumSize(QSize(0, 0))
        self.preliminary_diagnosis4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.preliminary_diagnosis4)

        self.prescriptions4 = QLineEdit(self.frame)
        self.prescriptions4.setObjectName(u"prescriptions4")
        self.prescriptions4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.prescriptions4)

        self.sick_leave_issued4 = QComboBox(self.frame)
        self.sick_leave_issued4.addItem("")
        self.sick_leave_issued4.addItem("")
        self.sick_leave_issued4.setObjectName(u"sick_leave_issued4")
        self.sick_leave_issued4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.sick_leave_issued4)

        self.label_3 = QLabel(self.frame)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: #A91D3A;\n"
"                                                                                    font-weight: bold;\n"
"                                                                                    font-size: 15pt;\n"
"                                                                                    background-color: none;\n"
"                                                                                    border: none;\n"
"                                                                                ")

        self.verticalLayout_5.addWidget(self.label_3)

        self.sick_leave_duration4 = QLineEdit(self.frame)
        self.sick_leave_duration4.setObjectName(u"sick_leave_duration4")
        self.sick_leave_duration4.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.sick_leave_duration4)


        self.verticalLayout_4.addLayout(self.verticalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(1, 1)

        self.verticalLayout.addLayout(self.verticalLayout_4)

        self.SaveVisits4 = QPushButton(self.frame)
        self.SaveVisits4.setObjectName(u"SaveVisits4")
        self.SaveVisits4.setStyleSheet(u"\n"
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

        self.verticalLayout.addWidget(self.SaveVisits4)

        self.verticalLayout.setStretch(1, 10)
        self.verticalLayout.setStretch(2, 3)

        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        RegMerWindow4.setCentralWidget(self.centralwidget)

        self.retranslateUi(RegMerWindow4)

        QMetaObject.connectSlotsByName(RegMerWindow4)
    # setupUi

    def retranslateUi(self, RegMerWindow4):
        RegMerWindow4.setWindowTitle(QCoreApplication.translate("RegMerWindow4", u"MainWindow", None))
        self.label_4.setText(QCoreApplication.translate("RegMerWindow4", u"\u041f\u043e\u0441\u0435\u0449\u0435\u043d\u0438\u0435:", None))
        self.name_patients4.setText("")
        self.doctor_id4.setPlaceholderText(QCoreApplication.translate("RegMerWindow4", u"\u0412\u0440\u0430\u0447", None))
        self.label_2.setText(QCoreApplication.translate("RegMerWindow4", u"\u0434\u0430\u0442\u0430 \u043f\u043e\u0441\u0435\u0449\u0435\u043d\u0438\u044f:", None))
        self.complaints4.setPlaceholderText(QCoreApplication.translate("RegMerWindow4", u"\u0436\u0430\u043b\u043e\u0431\u044b \u043f\u0430\u0446\u0438\u0435\u043d\u0442\u0430", None))
        self.preliminary_diagnosis4.setText("")
        self.preliminary_diagnosis4.setPlaceholderText(QCoreApplication.translate("RegMerWindow4", u"\u043f\u0440\u0435\u0434\u0432\u0430\u0440\u0438\u0442\u0435\u043b\u044c\u043d\u044b\u0439 \u0434\u0438\u0430\u0433\u043d\u043e\u0437", None))
        self.prescriptions4.setPlaceholderText(QCoreApplication.translate("RegMerWindow4", u"\u043d\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u0438\u044f \u0432\u0440\u0430\u0447\u0430", None))
        self.sick_leave_issued4.setItemText(0, QCoreApplication.translate("RegMerWindow4", u"\u0412\u044b\u043f\u0438\u0441\u0430\u043d", None))
        self.sick_leave_issued4.setItemText(1, QCoreApplication.translate("RegMerWindow4", u"\u041d\u0435\u0432\u044b\u043f\u0438\u0441\u0430\u043d", None))

        self.sick_leave_issued4.setPlaceholderText(QCoreApplication.translate("RegMerWindow4", u"\u0431\u043e\u043b\u044c\u043d\u0438\u0447\u043d\u044b\u0439 \u043b\u0438\u0441\u0442", None))
        self.label_3.setText(QCoreApplication.translate("RegMerWindow4", u"\u0435\u0441\u043b\u0438 \u0432\u044b\u043f\u0438\u0441\u0430\u043d:", None))
        self.sick_leave_duration4.setPlaceholderText(QCoreApplication.translate("RegMerWindow4", u"\u0441\u0440\u043e\u043a \u0431\u043e\u043b\u044c\u043d\u0438\u0447\u043d\u043e\u0433\u043e \u043b\u0438\u0441\u0442\u0430 (\u0435\u0441\u043b\u0438 \u0432\u044b\u043f\u0438\u0441\u0430\u043d)", None))
        self.SaveVisits4.setText(QCoreApplication.translate("RegMerWindow4", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi

