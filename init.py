import vtk
import sys
from PyQt5 import QtCore, QtGui,QtWidgets
from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor
from PyQt5.QtWidgets import QMainWindow, QApplication, QDialog, QFileDialog
from gui import Ui_MainWindow
from PyQt5 import Qt
# from qt_material import apply_stylesheet
from pathlib import Path
import utils
import os
import glob
from time import sleep
import matlab.engine
import numpy as np

class MainWindow(QMainWindow, Ui_MainWindow):

    polydata = vtk.vtkPolyData()
    initialSquareFolder = "./CreateSquares"
    alignedSquareFolder = "./AlignedSquares"
    finalSquareFolder = "./FinalSquares"
    colors = vtk.vtkNamedColors()

    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setupUi(self)
        self.loadMeshButton.clicked.connect(self.open_file_dialog)
        self.aligneMeshButton.clicked.connect(self.initialProcess)
        self.processMeshButton.clicked.connect(self.processMesh)
        self.callMatlalbButton.clicked.connect(self.callMatlab)
    def OpenVTK(self,path):
       
        # self.vtkWidget = QVTKRenderWindowInteractor(self.frame)
        # self.vl = Qt.QVBoxLayout() 
        # self.vl.addWidget(self.vtkWidget)

        # self.ren = vtk.vtkRenderer()
        # self.vtkWidget.GetRenderWindow().AddRenderer(self.ren)
        # self.iren = self.vtkWidget.GetRenderWindow().GetInteractor()
        # style = vtk.vtkInteractorStyleTrackballCamera()
        # self.iren.SetInteractorStyle(style)
        # # Create source
        # source = vtk.vtkSphereSource()
        # source.SetCenter(0, 0, 0)
        # source.SetRadius(5.0)
        self.polydata = utils.loadStl(path)
        # self.initialProcess()

        # Create a mapper
        
        self.mapper.SetInputData(self.polydata)
        colors = vtk.vtkNamedColors()
        # Create an actor
        
        self.actor.SetMapper(self.mapper)

        self.actor.GetProperty().SetDiffuse(0.8)
        self.actor.GetProperty().SetDiffuseColor(colors.GetColor3d('Silver'))
        self.actor.GetProperty().SetSpecular(0.3)
        self.actor.GetProperty().SetSpecularPower(60.0)
        axes_actor = vtk.vtkAxesActor()
        axes_actor.AxisLabelsOff()

        self.ren.AddActor(self.actor)
        self.ren.ResetCamera()
        self.ren.SetBackground(colors.GetColor3d('Gainsboro'))
        
        # self.setCentralWidget(self.frame)

        self.show()
        self.iren.Initialize()
        self.iren.Start()
        self.ren.GetRenderWindow().Render()
        self.console.append("File caricato: "+path)
        self.console.repaint()

    def initialProcess(self):

        self.console.append("Prendo la regione piu grande e allineo la mesh...")
        self.console.repaint()
        self.polydata = utils.getLargestRegion(self.polydata)
        utils.writeSTL(self.polydata,"temp.stl")
        #calcolo il piano di best fit
        # bestfitplane,plane = utils.getBestFitPlane(biggest)
        c,n = utils.bestFitVedo("temp.stl")
        #ruoto la mesh allineando la normale di plane a Z
        rotatedmesh = utils.aligneZ(self.polydata,c,n)[0]
        #calcolo il bounding box e allineo la Y con la direzione principale
        self.polydata = utils.aligneXY(rotatedmesh)
        utils.writeSTL(self.polydata, "./temppolydata.stl")
        self.mapper.SetInputData(self.polydata)
        self.actor.SetMapper(self.mapper)
        self.ren.ResetCamera()
        self.ren.GetRenderWindow().Render()
       
        return 
    
    def processMesh(self):        
        
        
        ratio = float(self.lineAR.text())
        side = int(self.lineDim.text())

        self.console.append("Effettuo la prima divisione con aspct ratio "+self.lineAR.text()+" ...")
        self.console.repaint()

        files = glob.glob(self.initialSquareFolder+"/*")
        for f in files:
            os.remove(f)
        
        files = glob.glob(self.alignedSquareFolder+"/*")
        for f in files:
            os.remove(f)

        files = glob.glob(self.finalSquareFolder+"/*")
        for f in files:
            os.remove(f)
                
        polytemp = utils.loadStl("./temppolydata.stl")

        [xBox,yBox] = utils.bBox(polytemp)
        
      
        dir = ""
        maxValue = max(xBox,yBox)
        minValue = min(xBox,yBox)       
  
        if (maxValue/minValue>ratio):            
            if (maxValue == yBox):
                dir = "y"
            else: dir = "x"
            utils.createSquares(polytemp,dir,ratio,self.initialSquareFolder,self.alignedSquareFolder)
            
        else:
            filename = self.alignedSquareFolder+"/quadrato0.stl"
            utils.writeSTL(polytemp,filename)
            narray = np.eye(4)
            fileR = self.alignedSquareFolder+"/mR0.txt"
            np.savetxt(fileR,narray,fmt='%.2f')
            fileT = self.alignedSquareFolder+"/mT0.txt"
            np.savetxt(fileT,narray,fmt='%.2f')

        
        # #plotto i tagli
        # mapperQ = vtk.vtkPolyDataMapper()
        # actorQ = vtk.vtkActor()
        # files = glob.glob(self.initialSquareFolder+"/*")
        # for f in files:     
        #     mesh = utils.loadStl(f)            
        #     mapperQ.SetInputData(mesh)
        #     actorQ.SetMapper(mapperQ)
        #     # actorQ.GetProperty().SetDiffuse(0.8)
        #     # actorQ.GetProperty().SetDiffuseColor(self.colors.GetColor3d('Yellow'))
        #     # actorQ.GetProperty().SetSpecular(0.3)
        #     # actorQ.GetProperty().SetSpecularPower(60.0)
        #     self.ren.AddActor(actorQ)
        #     self.ren.GetRenderWindow().Render()
        #     sleep(0.1) 
        #     self.ren.RemoveActor(actorQ)
        #     self.ren.GetRenderWindow().Render()
        #per ogni quadrato creato estraggo i quadrati da dare in input a Matlab

        self.console.append("Effettuo la divisione in quadratini con dimensione "+self.lineDim.text()+" ...")
        self.console.repaint()

        utils.getSquares(self.alignedSquareFolder,side,self.finalSquareFolder)
        #ora faccio triangolazione delauney
        utils.reTriangulation(self.finalSquareFolder)
        
        lst = os.listdir(self.finalSquareFolder) # your directory path
        appendFilter = vtk.vtkAppendPolyData()

        number_files = len(lst)/2    
        self.console.append("Sono state create "+str(int(number_files))+" patches...")
        self.console.repaint()
        # print(number_files)
        for i in range(int(number_files)):
            
            filename = self.alignedSquareFolder+"/quadratino" + str(i) + ".stl"
            polytemp = utils.loadStl(filename)
            appendFilter.AddInputData(polytemp)
            appendFilter.Update()
            
       
        transformT = vtk.vtkTransform()   
        transformT.Translate([80,0,0]) 

        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(appendFilter.GetOutput())
        transformFilter.SetTransform(transformT)
        transformFilter.Update()
        
        self.actorQ.RemoveAllObservers()
        self.mapperQ.SetInputData(transformFilter.GetOutput())
        self.actorQ.SetMapper(self.mapperQ)
        self.actorQ.GetProperty().SetDiffuse(0.8)
        self.actorQ.GetProperty().SetDiffuseColor(self.colors.GetColor3d('Teal'))
        self.actorQ.GetProperty().SetSpecular(0.3)
        self.actorQ.GetProperty().SetSpecularPower(60.0)
        self.ren.AddActor(self.actorQ)
        self.ren.GetRenderWindow().Render() 
     
        return

    def callMatlab(self):
        eng = matlab.engine.start_matlab()
        self.console.append("Chiamo il codice Matlab... ")
        self.console.repaint()
        lst = os.listdir(self.finalSquareFolder) # your directory path
        number_files = int(len(lst)/2)          
        Sam=Sqm=Sskm=Skum=0
        
        for i in range(number_files):            
            filename = self.finalSquareFolder+"/quadratinoDlny" + str(i) + ".stl"
            self.console.append("Processo la patch "+ str(i))
            self.console.repaint()
            [res,Sa,Sq,Ssk,Sku] = eng.feval( "roughness_eval_3", str(filename), nargout=5)
            Sam=Sam+Sa
            Sqm=Sqm+Sq
            Sskm=Sskm+Ssk
            Skum=Skum+Sku
            self.console.append(res)
            self.console.repaint()
        eng.quit()
        Sam=Sam/number_files
        Sqm=Sqm/number_files
        Sskm=Sskm/number_files
        Skum=Skum/number_files
        self.console.append("Valore medio Sam "+ str(round(Sam,3))+ "\nValore medio Sqm "+ str(round(Sqm,3))+ "\nValore medio Sskm "+ str(round(Sskm,3))+ "\nValore medio Skum "+ str(round(Skum,3)))
        self.console.repaint()

    def open_file_dialog(self):

        dialog = QtWidgets.QFileDialog(self)
        dialog.setDirectory(r'C:/Documents')
        dialog.setFileMode(QtWidgets.QFileDialog.FileMode.ExistingFiles)
        dialog.setNameFilter("Images (*.ply *.stl)")
        dialog.setViewMode(QtWidgets.QFileDialog.ViewMode.List)
        if dialog.exec():
            filenames = dialog.selectedFiles()
            path = str(Path(filenames[0]))
            
            # if filenames:
            #     self.file_list.addItems([str(Path(filename)) for filename in filenames])
            self.OpenVTK(path)

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Force the style to be the same on all OSs:
    app.setStyle("Fusion")

    # Now use a palette to switch to dark colors:
    palette = QtGui.QPalette()
    palette.setColor(QtGui.QPalette.Window, QtGui.QColor(53, 53, 53))
    palette.setColor(QtGui.QPalette.WindowText, QtCore.Qt.white)
    palette.setColor(QtGui.QPalette.Base, QtGui.QColor(25, 25, 25))
    palette.setColor(QtGui.QPalette.AlternateBase, QtGui.QColor(53, 53, 53))
    palette.setColor(QtGui.QPalette.ToolTipBase, QtCore.Qt.black)
    palette.setColor(QtGui.QPalette.ToolTipText, QtCore.Qt.white)
    palette.setColor(QtGui.QPalette.Text, QtCore.Qt.white)
    palette.setColor(QtGui.QPalette.Button, QtGui.QColor(53, 53, 53))
    palette.setColor(QtGui.QPalette.ButtonText, QtCore.Qt.white)
    palette.setColor(QtGui.QPalette.BrightText, QtCore.Qt.red)
    palette.setColor(QtGui.QPalette.Link, QtGui.QColor(42, 130, 218))
    palette.setColor(QtGui.QPalette.Highlight, QtGui.QColor(42, 130, 218))
    palette.setColor(QtGui.QPalette.HighlightedText, QtCore.Qt.black)
    app.setPalette(palette)
    # apply_stylesheet(app, theme='dark_amber.xml')
    window = MainWindow()
    window.resize(1000,1000)
    window.show()
    sys.exit(app.exec_())