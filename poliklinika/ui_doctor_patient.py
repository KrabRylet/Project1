# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Doc_patient.ui'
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
    QHeaderView, QMainWindow, QSizePolicy, QTableView,
    QVBoxLayout, QWidget)

class Ui_DoctorPatientWindow(object):
    def setupUi(self, DoctorPatientWindow):
        if not DoctorPatientWindow.objectName():
            DoctorPatientWindow.setObjectName(u"DoctorPatientWindow")
        DoctorPatientWindow.resize(471, 705)
        DoctorPatientWindow.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #fffff\n"
"            ")
        self.centralwidget = QWidget(DoctorPatientWindow)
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
        self.frame_9 = QFrame(self.frame_5)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"                                                                        ")
        self.frame_9.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_3 = QGridLayout(self.frame_9)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.Doctor_PatientBd = QTableView(self.frame_9)
        self.Doctor_PatientBd.setObjectName(u"Doctor_PatientBd")
        self.Doctor_PatientBd.setStyleSheet(u"            QTableView {\n"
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

        self.gridLayout_3.addWidget(self.Doctor_PatientBd, 0, 0, 1, 1)


        self.verticalLayout_9.addWidget(self.frame_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")

        self.verticalLayout_9.addLayout(self.horizontalLayout_10)

        self.verticalLayout_9.setStretch(0, 5)

        self.gridLayout.addWidget(self.frame_5, 0, 0, 1, 1)

        DoctorPatientWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(DoctorPatientWindow)

        QMetaObject.connectSlotsByName(DoctorPatientWindow)
    # setupUi

    def retranslateUi(self, DoctorPatientWindow):
        DoctorPatientWindow.setWindowTitle(QCoreApplication.translate("DoctorPatientWindow", u"MainWindow", None))
    # retranslateUi

