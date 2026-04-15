from PyQt5 import QtCore, QtGui, QtWidgets
from pathlib import Path
from PyQt5 import Qt
from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor
import vtk

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        # MainWindow.resize(743, 430)
        self.setStyleSheet("background-color: dark grey;") 

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        #bottoni
        self.loadMeshButton = QtWidgets.QPushButton()
        self.loadMeshButton.setObjectName("loadMesh")
        self.aligneMeshButton = QtWidgets.QPushButton()
        self.aligneMeshButton.setObjectName("aligneMesh")
        self.processMeshButton = QtWidgets.QPushButton()
        self.processMeshButton.setObjectName("processMesh")
        self.callMatlalbButton = QtWidgets.QPushButton()
        self.callMatlalbButton.setObjectName("callMatlab")

        #text box
        self.labelAR = QtWidgets.QLabel("Aspect Ratio:")
        self.labelAR.setObjectName("labelAR")
        self.lineAR = QtWidgets.QLineEdit()
        self.lineAR.setObjectName("lineAR")

        self.labelDim = QtWidgets.QLabel("Dimension:")
        self.labelDim.setObjectName("labelDim")
        self.lineDim = QtWidgets.QLineEdit()
        self.lineDim.setObjectName("lineDim")
        
        self.frame = QtWidgets.QFrame()
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.vtkWidget = QVTKRenderWindowInteractor(self.frame)
        self.vl = Qt.QVBoxLayout() 
        self.vl.addWidget(self.vtkWidget)
        self.frame.setLayout(self.vl)

        self.ren = vtk.vtkRenderer()
        self.vtkWidget.GetRenderWindow().AddRenderer(self.ren)
        self.iren = self.vtkWidget.GetRenderWindow().GetInteractor()
        style = vtk.vtkInteractorStyleTrackballCamera()
        self.iren.SetInteractorStyle(style)
        self.mapper = vtk.vtkPolyDataMapper()
        self.actor = vtk.vtkActor()
        self.mapperQ = vtk.vtkPolyDataMapper()
        self.actorQ = vtk.vtkActor()

        self.console = QtWidgets.QTextBrowser()
        self.console.setObjectName("console")
        self.console.setMinimumHeight(300)
        # self.console.resize(5,1)
   
        self.layout = QtWidgets.QGridLayout(self.centralwidget)
        self.layout.setColumnStretch(0, 1)
        self.layout.setColumnStretch(1, 4)  
        self.layout.addWidget(self.loadMeshButton,0,0,QtCore.Qt.AlignTop)
        self.layout.addWidget(self.aligneMeshButton,1,0,QtCore.Qt.AlignTop)
             
       
        self.layout.addWidget(self.labelAR, 2, 0,QtCore.Qt.AlignTop)
        self.layout.addWidget(self.lineAR, 3, 0,QtCore.Qt.AlignTop)
        self.layout.addWidget(self.labelDim, 4, 0,QtCore.Qt.AlignTop)
        self.layout.addWidget(self.lineDim, 5, 0,QtCore.Qt.AlignTop)

        self.layout.addWidget(self.processMeshButton,6,0,QtCore.Qt.AlignTop) 
        self.layout.addWidget(self.callMatlalbButton,7, 0,QtCore.Qt.AlignTop)

        self.layout.addWidget(self.frame,0,1,7,1)
        self.layout.addWidget(self.console,7,1,QtCore.Qt.AlignBottom)

        MainWindow.setCentralWidget(self.centralwidget)
              
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        
        self.loadMeshButton.setText(_translate("MainWindow", "load mesh"))
        self.processMeshButton.setText(_translate("MainWindow", "process mesh"))
        self.aligneMeshButton.setText(_translate("MainWindow", "aligne mesh"))
        self.callMatlalbButton.setText(_translate("MainWindow", "call Matlab"))

        self.lineAR.setText(_translate("MainWindow", "1.5"))
        self.lineDim.setText(_translate("MainWindow", "15"))
    
