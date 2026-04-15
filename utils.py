import vtk
import numpy as np
import vedo as vd
import os, os.path
import glob

def render(polydata):
    colors = vtk.vtkNamedColors()

    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputData(polydata)

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.GetProperty().SetDiffuse(0.8)
    actor.GetProperty().SetDiffuseColor(colors.GetColor3d('LightSteelBlue'))
    actor.GetProperty().SetSpecular(0.3)
    actor.GetProperty().SetSpecularPower(60.0)
    axes_actor = vtk.vtkAxesActor()
    axes_actor.AxisLabelsOff()
    # Create a rendering window and renderer
    ren = vtk.vtkRenderer()
    renWin = vtk.vtkRenderWindow()
    renWin.AddRenderer(ren)
    renWin.SetWindowName('ReadSTL')

    # Create a renderwindowinteractor
    iren = vtk.vtkRenderWindowInteractor()
    style = vtk.vtkInteractorStyleTrackballCamera()
    iren.SetInteractorStyle(style)

    iren.SetRenderWindow(renWin)

    # Assign actor to the renderer
    ren.AddActor(axes_actor)
    ren.AddActor(actor)
    ren.SetBackground(colors.GetColor3d('DarkOliveGreen'))

    # Enable user interface interactor
    iren.Initialize()
    renWin.Render()
    iren.Start()

def rendertwomesh(polydata1,polydata2):
    colors = vtk.vtkNamedColors()

    mapper1 = vtk.vtkPolyDataMapper()
    mapper1.SetInputData(polydata1)

    mapper2 = vtk.vtkPolyDataMapper()
    mapper2.SetInputData(polydata2)

    actor1 = vtk.vtkActor()
    actor1.SetMapper(mapper1)
    actor1.GetProperty().SetDiffuse(0.8)
    actor1.GetProperty().SetDiffuseColor(colors.GetColor3d('Banana'))
    actor1.GetProperty().SetSpecular(0.3)
    actor1.GetProperty().SetOpacity(0.7)
    actor1.GetProperty().SetSpecularPower(60.0)

    actor2 = vtk.vtkActor()
    actor2.SetMapper(mapper2)
    actor2.GetProperty().SetDiffuse(0.8)
    actor2.GetProperty().SetDiffuseColor(colors.GetColor3d('LightSteelBlue'))
    actor2.GetProperty().SetSpecular(0.3)
    actor2.GetProperty().SetOpacity(0.7)
    actor2.GetProperty().SetSpecularPower(60.0)

    axes_actor = vtk.vtkAxesActor()
    axes_actor.AxisLabelsOff()

    # Create a rendering window and renderer
    ren = vtk.vtkRenderer()
    renWin = vtk.vtkRenderWindow()
    renWin.AddRenderer(ren)
    renWin.SetWindowName('ReadSTL')
     
    
    # Create a renderwindowinteractor
    iren = vtk.vtkRenderWindowInteractor()
    style = vtk.vtkInteractorStyleTrackballCamera()
    iren.SetInteractorStyle(style)

    iren.SetRenderWindow(renWin)

    # Assign actor to the renderer
    ren.AddActor(axes_actor)
    ren.AddActor(actor1)
    ren.AddActor(actor2)
    ren.SetBackground(colors.GetColor3d('SlateGray'))

    # Enable user interface interactor
    iren.Initialize()
    renWin.Render()
    iren.Start()

def loadStl(fname):
    """Load the given STL file, and return a vtkPolyData object for it."""
    reader = vtk.vtkSTLReader()
    reader.SetFileName(fname)
    reader.Update()
    polydata = reader.GetOutput()
    return polydata

def writeSTL(polydata,filename):
    stlWriter = vtk.vtkSTLWriter()
    stlWriter.SetFileName(filename)
    stlWriter.SetInputData(polydata)
    stlWriter.SetFileTypeToBinary()
    stlWriter.Write()

    return 

def getLargestRegion(polydata):
    filt = vtk.vtkConnectivityFilter()
    filt.SetInputData(polydata)
    filt.SetExtractionModeToLargestRegion()
    filt.Update()
    return filt.GetOutput()

def bestFitVedo(filename):
    mesh = vd.Mesh(filename).decimate(fraction=0.005)
    plane = vd.fit_plane(mesh.vertices)          
    # plt = vd.Plotter()
    # plt += mesh.alpha(0.1)
    # plt += plane
    # plt += vd.Points(mesh.vertices)
    # plt += vd.Arrow(plane.center, plane.center+plane.normal/5)
    # plt.show().close()
   
    return plane.center,plane.normal

def getBestFitPlane(polydata): #questo non fa
    
    center = [0,0,0]
    normal = [0,0,0]
    vtk.vtkPlane.ComputeBestFittingPlane(polydata.GetPoints(), center, normal)
    plane = vtk.vtkPlane()
    
    plane.SetNormal(normal)
    plane.SetOrigin(center)
    
    planesource = vtk.vtkPlaneSource()
    planesource.SetCenter(plane.GetOrigin())
    planesource.SetNormal(plane.GetNormal())    
    planesource.Update()

    return planesource.GetOutput(),plane

def aligneZ(polydata,c,n):
    #prima sposto l'origine nel centro c e poi allineo z alla normale n
    transformT = vtk.vtkTransform()   
    transformT.Translate(-c) 

    transformFilter = vtk.vtkTransformFilter()
    transformFilter.SetInputData(polydata)
    transformFilter.SetTransform(transformT)
    transformFilter.Update()
    polydatatransf = transformFilter.GetOutput()

    
    v = [n[0],0,n[2]] #annullo la componente Y cosi giacciono sullo stesso piano (CONTROLLARE)
    if (n[2]<0):
        w = [0,0,-1]
    else: w = [0,0,1]
    
    crossVec = np.cross(v,w) # Calc axis of rotation
    angle = np.arccos(np.dot(v,w)) # Calc rotation angle
   
    transformR = vtk.vtkTransform()   
    transformR.RotateWXYZ(np.rad2deg(angle), crossVec) # Rotate it along direction vector

    transformFilter2 = vtk.vtkTransformFilter()
    transformFilter2.SetInputData(polydatatransf)
    transformFilter2.SetTransform(transformR)
    transformFilter2.Update()      

    return transformFilter2.GetOutput(),[transformR,transformT]

def aligneXY(polydata): 
    obbTree = vtk.vtkOBBTree()

    center = [0,0,0] 
    max = [0,0,0] 
    mid = [0,0,0] 
    min = [0,0,0] 
    size = [0,0,0] 
    # obbTree.SetDataSet(polydata)
    # obbTree.SetMaxLevel(5)
    # obbTree.BuildLocator()
    obbTree.ComputeOBB( polydata, center, max, mid, min, size )
    # oBBpoly = vtk.vtkPolyData()
    # obbTree.GenerateRepresentation(0, oBBpoly)    
    # rendertwomesh(polydata,oBBpoly)

    w = [0,1,0]
    max = max/np.sqrt(max[0]*max[0] + max[1]*max[1] + max[2]*max[2])
    
    maxv = [max[0],max[1],0]

    crossVec = np.cross(maxv,w) # Calc axis of rotation
    angle = np.arccos(np.dot(maxv,w)) # Calc rotation angle
 
    transformR = vtk.vtkTransform()   
    transformR.RotateWXYZ(np.rad2deg(angle), crossVec) # Rotate it along direction vector

    transformFilter = vtk.vtkTransformFilter()
    transformFilter.SetInputData(polydata)
    transformFilter.SetTransform(transformR)
    transformFilter.Update()    

    return transformFilter.GetOutput()

def cutVertical(polydata,dir):
    plane = vtk.vtkPlane()
    plane.SetOrigin(polydata.GetCenter())
    if (dir == "R"):
        plane.SetNormal(1, 0, 0)
    else:
        plane.SetNormal(-1,0,0)
    clipper = vtk.vtkClipPolyData()
    clipper.SetInputData(polydata)
    clipper.SetClipFunction(plane)
    clipper.SetValue(0)
    clipper.Update()
   
    return clipper.GetOutput()

def cutHorizontal(polydata,dir):
    plane = vtk.vtkPlane()
    plane.SetOrigin(polydata.GetCenter())
    if (dir == "U"):
        plane.SetNormal(0, 1, 0)
    else:
        plane.SetNormal(0, -1, 0)

    clipper = vtk.vtkClipPolyData()
    clipper.SetInputData(polydata)
    clipper.SetClipFunction(plane)
    clipper.SetValue(0)
    clipper.Update()
   
    return clipper.GetOutput()

def bBox(polydata):
    
    [xmin,xmax,ymin,ymax,zmin,zmax] = polydata.GetBounds()
   
    xBox = np.abs(xmax-xmin)
    yBox = np.abs(ymax-ymin)
    return xBox,yBox
   
def arrayFromVTKMatrix(vmatrix):
  """Return vtkMatrix4x4 or vtkMatrix3x3 elements as numpy array.
  The returned array is just a copy and so any modification in the array will not affect the input matrix.
  To set VTK matrix from a numpy array, use :py:meth:`vtkMatrixFromArray` or
  :py:meth:`updateVTKMatrixFromArray`.
  """
  from vtk import vtkMatrix4x4
  from vtk import vtkMatrix3x3
  import numpy as np
  if isinstance(vmatrix, vtkMatrix4x4):
    matrixSize = 4
  elif isinstance(vmatrix, vtkMatrix3x3):
    matrixSize = 3
  else:
    raise RuntimeError("Input must be vtk.vtkMatrix3x3 or vtk.vtkMatrix4x4")
  narray = np.eye(matrixSize)
  vmatrix.DeepCopy(narray.ravel(), vmatrix)
  return narray

def createSquares(polydata,dir,ratio,squareFolder,alignedSquareFolder):    

    if (dir == "y"):
        r1 = cutHorizontal(polydata,"U") 
        r2 = cutHorizontal(polydata,"D")

        [xBox,yBox] = bBox(r1)
        maxValue = max(xBox,yBox)
        minValue = min(xBox,yBox)       
        
        if (maxValue/minValue>ratio):       
            createSquares(r1,dir,ratio,squareFolder,alignedSquareFolder)
            createSquares(r2,dir,ratio,squareFolder,alignedSquareFolder)
        else: 
            
            lst = os.listdir(squareFolder) # your directory path
            number_files = len(lst)
            filename1 = squareFolder+"/quadrato" + str(number_files) + ".stl"
            biggestr1 = getLargestRegion(r1)        
            writeSTL(biggestr1,filename1)

            c1,n1 = bestFitVedo(filename1)
            rotatedmeshr1,[R,T] = aligneZ(biggestr1,c1,n1)
            #####
            npR = arrayFromVTKMatrix(R.GetMatrix())
            npT = arrayFromVTKMatrix(T.GetMatrix())
            fileR = alignedSquareFolder+"/mR" + str(number_files) + ".txt"
            np.savetxt(fileR,npR,fmt='%.2f')
            fileT = alignedSquareFolder+"/mT" + str(number_files) + ".txt"
            np.savetxt(fileT,npT,fmt='%.2f')
            #####
            filenamerot1 = alignedSquareFolder+"/quadrato" + str(number_files) + ".stl"
            writeSTL(rotatedmeshr1,filenamerot1)

            filename2 = squareFolder+"/quadrato" + str(number_files+1) + ".stl"
            biggestr2 = getLargestRegion(r2)
            writeSTL(biggestr2,filename2)   

            c2,n2 = bestFitVedo(filename2)
            rotatedmeshr2,[R,T] = aligneZ(biggestr2,c2,n2)    
            #####  
            npR = arrayFromVTKMatrix(R.GetMatrix())
            npT = arrayFromVTKMatrix(T.GetMatrix())
            fileR = alignedSquareFolder+"/mR" + str(number_files+1) + ".txt"
            np.savetxt(fileR,npR,fmt='%.2f')
            fileT = alignedSquareFolder+"/mT" + str(number_files+1) + ".txt"
            np.savetxt(fileT,npT,fmt='%.2f')
            #####
            filenamerot2 = alignedSquareFolder+"/quadrato" + str(number_files+1) + ".stl"
            writeSTL(rotatedmeshr2,filenamerot2)

            return    
                           

    else:
        r1 = cutVertical(polydata,"L") 
        r2 = cutVertical(polydata,"R")

        [xBox,yBox] = bBox(r1)
        maxValue = max(xBox,yBox)
        minValue = min(xBox,yBox)       
        
        if (maxValue/minValue>ratio):             
            createSquares(r1,dir,ratio,squareFolder,alignedSquareFolder)
            createSquares(r2,dir,ratio,squareFolder,alignedSquareFolder)      
            
        else: 
            lst = os.listdir(squareFolder) # your directory path
            number_files = len(lst)
            filename1 = squareFolder+"/quadrato" + str(number_files) + ".stl"
            biggestr1 = getLargestRegion(r1)
            writeSTL(biggestr1,filename1)

            c1,n1 = bestFitVedo(filename1)
            rotatedmeshr1,[R,T] = aligneZ(biggestr1,c1,n1)
            #####
            npR = arrayFromVTKMatrix(R.GetMatrix())
            npT = arrayFromVTKMatrix(T.GetMatrix())
            fileR = alignedSquareFolder+"/mR" + str(number_files) + ".txt"
            np.savetxt(fileR,npR,fmt='%.2f')
            fileT = alignedSquareFolder+"/mT" + str(number_files) + ".txt"
            np.savetxt(fileT,npT,fmt='%.2f')   
            #####
            filenamerot1 = alignedSquareFolder+"/quadrato" + str(number_files) + ".stl"
            writeSTL(rotatedmeshr1,filenamerot1)

            filename2 = squareFolder+"/quadrato" + str(number_files+1) + ".stl"
            biggestr2 = getLargestRegion(r2)
            writeSTL(biggestr2,filename2)        

            c2,n2 = bestFitVedo(filename2)
            rotatedmeshr2,[R,T] = aligneZ(biggestr2,c2,n2)
            #####
            npR = arrayFromVTKMatrix(R.GetMatrix())
            npT = arrayFromVTKMatrix(T.GetMatrix())
            fileR = alignedSquareFolder+"/mR" + str(number_files+1) + ".txt"
            np.savetxt(fileR,npR,fmt='%.2f')
            fileT = alignedSquareFolder+"/mT" + str(number_files+1) + ".txt"
            np.savetxt(fileT,npT,fmt='%.2f')    
            #####
            filenamerot2 = alignedSquareFolder+"/quadrato" + str(number_files+1) + ".stl"
            writeSTL(rotatedmeshr2,filenamerot2)

            return    
             
def getSquares(alignedSquareFolder,step,finalSquareFolder):
    
    files = glob.glob(alignedSquareFolder+"/*.stl")
    indiceQ = 0
    for f in files:        
    
        mesh = loadStl(f)
        [xBox,yBox] = bBox(mesh)
        c1 = [0,0,0]
        c2 = [0,0,0]
        c3 = [0,0,0]
        c4 = [0,0,0]
        if (min(xBox,yBox)/step>2):          
            fourCut(mesh,step,finalSquareFolder,alignedSquareFolder,c1,c2,c3,c4,indiceQ)     
        else:
            lst = os.listdir(finalSquareFolder) # your directory path
            number_files = len(lst)        
            filenamerot1 = finalSquareFolder+"/quadratino" + str(number_files) + ".stl"
            writeSTL(mesh,filenamerot1)
            
            ####
            transformT = vtk.vtkTransform()   
            transformT.Translate(c1) 
            transformFilter = vtk.vtkTransformFilter()
            transformFilter.SetInputData(mesh)
            transformFilter.SetTransform(transformT)
            transformFilter.Update()
            polydatatransf = transformFilter.GetOutput()
            
            fileT = alignedSquareFolder+"/mT" + str(indiceQ) + ".txt"
            matrixT = np.loadtxt(fileT, usecols=range(4))
            transform = vtk.vtkTransform()   
            transform.SetMatrix(numpyToVTK(matrixT))
            transformFilter = vtk.vtkTransformFilter()
            transformFilter.SetInputData(polydatatransf)
            transformFilter.SetTransform(transform.GetInverse())
            transformFilter.Update()
            polydatatransf2 = transformFilter.GetOutput()
            filename = alignedSquareFolder+"/quadratino" + str(number_files) + ".stl"
            writeSTL(polydatatransf2,filename)  
            ####
        indiceQ = indiceQ+1
        
    return

def numpyToVTK(data):
    m = vtk.vtkMatrix4x4()
    # make some numpy arrays    
    b = np.zeros((4,4))
    # copy from numpy to vtkMatrix4x4
    m.DeepCopy(data.ravel())
    # copy from vtkMatrix4x4 to numpy
    m.DeepCopy(b.ravel(), m)
    return m

def fourCut(mesh,step,finalSquareFolder,alignedSquareFolder,c1,c2,c3,c4,indiceQ):

    r1 = cutHorizontal(mesh,"D") 
    r11 = cutVertical(r1,"L") 
    r12 = cutVertical(r1,"R")
    r2 = cutHorizontal(mesh,"U")
    r21 = cutVertical(r2,"L") 
    r22 = cutVertical(r2,"R")
    
    filename1 = "quadratinoTemp.stl"

    r11 = getLargestRegion(r11)
    writeSTL(r11,filename1)
    c,n = bestFitVedo(filename1)
    c1 = c1+c
    r11 = aligneZ(r11,c,n)[0] 
    
    r12 = getLargestRegion(r12)
    writeSTL(r12,filename1)
    c,n = bestFitVedo(filename1)
    c2 = c2+c
    r12 = aligneZ(r12,c,n)[0] 

    r21 = getLargestRegion(r21)
    writeSTL(r21,filename1)
    c,n = bestFitVedo(filename1)
    c3 = c3+c
    r21 = aligneZ(r21,c,n)[0] 

    r22 = getLargestRegion(r22)
    writeSTL(r22,filename1)
    c,n = bestFitVedo(filename1)
    c4 = c4+c
    r22 = aligneZ(r22,c,n)[0] 
   
    if (min(bBox(r11))/step>2):
        fourCut(r11,step,finalSquareFolder,alignedSquareFolder,c1,c1,c1,c1,indiceQ)
    else:
        lst = os.listdir(finalSquareFolder) # your directory path
        number_files = len(lst)        
        filenamerot1 = finalSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(r11,filenamerot1)

        ####
        transformT = vtk.vtkTransform()   
        transformT.Translate(c1) 
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(r11)
        transformFilter.SetTransform(transformT)
        transformFilter.Update()
        polydatatransf = transformFilter.GetOutput()

        fileT = alignedSquareFolder+"/mT" + str(indiceQ) + ".txt"
        matrixT = np.loadtxt(fileT, usecols=range(4))

        transform = vtk.vtkTransform()   
        transform.SetMatrix(numpyToVTK(matrixT))
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(polydatatransf)
        transformFilter.SetTransform(transform.GetInverse())
        transformFilter.Update()
        polydatatransf2 = transformFilter.GetOutput()


        filename = alignedSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(polydatatransf2,filename)
        #####

    if (min(bBox(r12))/step>2):
        fourCut(r12,step,finalSquareFolder,alignedSquareFolder,c2,c2,c2,c2,indiceQ)
    else:
        lst = os.listdir(finalSquareFolder) # your directory path
        number_files = len(lst)       
        filenamerot1 = finalSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(r12,filenamerot1)
        ####
        transformT = vtk.vtkTransform()   
        transformT.Translate(c2) 
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(r12)
        transformFilter.SetTransform(transformT)
        transformFilter.Update()
        polydatatransf = transformFilter.GetOutput()

        fileT = alignedSquareFolder+"/mT" + str(indiceQ) + ".txt"
        matrixT = np.loadtxt(fileT, usecols=range(4))

        transform = vtk.vtkTransform()   
        transform.SetMatrix(numpyToVTK(matrixT))
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(polydatatransf)
        transformFilter.SetTransform(transform.GetInverse())
        transformFilter.Update()
        polydatatransf2 = transformFilter.GetOutput()

      
        filename = alignedSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(polydatatransf2,filename)

        #####
    
    if (min(bBox(r21))/step>2):
        fourCut(r21,step,finalSquareFolder,alignedSquareFolder,c3,c3,c3,c3,indiceQ)
    else:
        lst = os.listdir(finalSquareFolder) # your directory path
        number_files = len(lst)        
        filenamerot1 = finalSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(r21,filenamerot1)
        ####
        transformT = vtk.vtkTransform()   
        transformT.Translate(c3) 
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(r21)
        transformFilter.SetTransform(transformT)
        transformFilter.Update()
        polydatatransf = transformFilter.GetOutput()

        fileT = alignedSquareFolder+"/mT" + str(indiceQ) + ".txt"
        matrixT = np.loadtxt(fileT, usecols=range(4))

        transform = vtk.vtkTransform()   
        transform.SetMatrix(numpyToVTK(matrixT))
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(polydatatransf)
        transformFilter.SetTransform(transform.GetInverse())
        transformFilter.Update()
        polydatatransf2 = transformFilter.GetOutput()


        filename = alignedSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(polydatatransf2,filename)

        #####

    if (min(bBox(r22))/step>2):
        fourCut(r22,step,finalSquareFolder,alignedSquareFolder,c4,c4,c4,c4,indiceQ)
    else:
        lst = os.listdir(finalSquareFolder) # your directory path
        number_files = len(lst)        
        filenamerot1 = finalSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(r22,filenamerot1)
        ####
        transformT = vtk.vtkTransform()   
        transformT.Translate(c4) 
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(r22)
        transformFilter.SetTransform(transformT)
        transformFilter.Update()
        polydatatransf = transformFilter.GetOutput()

        fileT = alignedSquareFolder+"/mT" + str(indiceQ) + ".txt"
        matrixT = np.loadtxt(fileT, usecols=range(4))

        transform = vtk.vtkTransform()   
        transform.SetMatrix(numpyToVTK(matrixT))
        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(polydatatransf)
        transformFilter.SetTransform(transform.GetInverse())
        transformFilter.Update()
        polydatatransf2 = transformFilter.GetOutput()

        filename = alignedSquareFolder+"/quadratino" + str(number_files) + ".stl"
        writeSTL(polydatatransf2,filename)
        
        #####

    return

def reTriangulation(finalSquareFolder):
    files = glob.glob(finalSquareFolder+"/*")
    c = 0
    for f in files:        

        mesh = loadStl(f)
        ### traslo la mesh di 100 su Z
        transformT = vtk.vtkTransform()   
        transformT.Translate([0,0,100]) 

        transformFilter = vtk.vtkTransformFilter()
        transformFilter.SetInputData(mesh)
        transformFilter.SetTransform(transformT)
        transformFilter.Update()
        polydatatransf = transformFilter.GetOutput()
        ###
        profile = vtk.vtkPolyData()
        profile.SetPoints(polydatatransf.GetPoints())

        # Perform a 2D Delaunay triangulation on them.
        delny = vtk.vtkDelaunay2D()
        delny.SetInputData(profile)
        delny.SetTolerance(0.001)
        delny.Update()

        normals = vtk.vtkPolyDataNormals()
        normals.SetInputData(delny.GetOutput());
        normals.ConsistencyOn()
        normals.ComputeCellNormalsOn()
        normals.ComputePointNormalsOn()
        normals.SplittingOff()
        normals.Update()
        if (normals.GetOutput().GetPointData().GetNormals().GetTuple(0)[2]<0):
            normals.FlipNormalsOn()
            normals.Update()
        
        filename = finalSquareFolder+"/quadratinoDlny" + str(c) + ".stl"
        writeSTL(normals.GetOutput(),filename)
        c = c + 1


    return

def makeGrid(finalSquareFolder,gridX,gridY):

    c = 0
    for i in range(gridX*gridY):
        filename = finalSquareFolder+"/quadratinoDlny" + c + ".stl"

