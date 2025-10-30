# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'red5.ui'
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
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_RedMerWindow5(object):
    def setupUi(self, RedMerWindow5):
        if not RedMerWindow5.objectName():
            RedMerWindow5.setObjectName(u"RedMerWindow5")
        RedMerWindow5.resize(520, 745)
        RedMerWindow5.setMinimumSize(QSize(520, 745))
        RedMerWindow5.setMaximumSize(QSize(520, 745))
        RedMerWindow5.setStyleSheet(u"font-family: Noto Sans SC;\n"
"                background-color: #151515\n"
"            ")
        self.centralwidget = QWidget(RedMerWindow5)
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


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.area5R = QLineEdit(self.frame)
        self.area5R.setObjectName(u"area5R")
        self.area5R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.area5R)

        self.nurse_count5R = QLineEdit(self.frame)
        self.nurse_count5R.setObjectName(u"nurse_count5R")
        self.nurse_count5R.setMinimumSize(QSize(0, 0))
        self.nurse_count5R.setStyleSheet(u"background-color: #C73659;\n"
"                                                                            color: #F4EBDB;border-radius: 7px;\n"
"font-size: 30pt;\\ncolor: white;\\npadding-left: 10px;\n"
"                                                                        ")

        self.verticalLayout_5.addWidget(self.nurse_count5R)


        self.verticalLayout_4.addLayout(self.verticalLayout_5)

        self.verticalSpacer = QSpacerItem(20, 300, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.verticalLayout_4.setStretch(0, 2)
        self.verticalLayout_4.setStretch(1, 1)

        self.verticalLayout.addLayout(self.verticalLayout_4)

        self.SaveVisits5R = QPushButton(self.frame)
        self.SaveVisits5R.setObjectName(u"SaveVisits5R")
        self.SaveVisits5R.setStyleSheet(u"\n"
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

        self.verticalLayout.addWidget(self.SaveVisits5R)

        self.verticalLayout.setStretch(1, 10)
        self.verticalLayout.setStretch(2, 3)

        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.frame, 0, 0, 1, 1)

        RedMerWindow5.setCentralWidget(self.centralwidget)

        self.retranslateUi(RedMerWindow5)

        QMetaObject.connectSlotsByName(RedMerWindow5)
    # setupUi

    def retranslateUi(self, RedMerWindow5):
        RedMerWindow5.setWindowTitle(QCoreApplication.translate("RedMerWindow5", u"MainWindow", None))
        self.label_4.setText(QCoreApplication.translate("RedMerWindow5", u"\u0423\u0447\u0430\u0441\u0442\u043e\u043a", None))
        self.area5R.setPlaceholderText(QCoreApplication.translate("RedMerWindow5", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 \u0443\u0447\u0430\u0441\u0442\u043a\u0430", None))
        self.nurse_count5R.setText("")
        self.nurse_count5R.setPlaceholderText(QCoreApplication.translate("RedMerWindow5", u"\u041a\u043e\u043b-\u0432\u043e \u043c\u0435\u0434\u0441\u0435\u0441\u0442\u0451\u0440", None))
        self.SaveVisits5R.setText(QCoreApplication.translate("RedMerWindow5", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
    # retranslateUi

