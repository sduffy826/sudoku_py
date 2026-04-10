# Notes:
# Grid - they are the 3x3 area's within the puzzle, Grid 1 occupies row0-row2,col-col2, Grid 9 is row7-9,col7-9


# Routine just for testing
def getPuzzle():
  puzzle = [[7,9,0,4,6,0,0,0,8],
            [8,4,6,0,0,0,0,9,5],
            [2,0,0,1,0,8,0,7,6],
            [4,5,0,8,1,6,3,0,0],
            [6,0,7,0,3,0,0,4,0],
            [3,0,0,0,5,0,8,6,9],
            [0,0,0,9,8,0,7,0,0],
            [9,2,3,5,0,0,0,0,0],
            [5,0,0,6,0,3,9,0,0]]
  return puzzle

def getEmptyPuzzle():
  puzzle = [[0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0]]
  return puzzle

# U T I L I T Y   F U N C T I O N S
# ------------------------------------------------------------------------------

#  Making sure the 'value' is possible for the row/col/grid
def cellPositionPossibleForValue(thePuzzle,row,col,value):
  if thePuzzle[row][col] != 0 or value < 0 or value > 10: 
    return False
  
  if 1 == 0 and row == 0 and col == 2 and value == 1:
    print("in cellPositionPossibleForValue ({},{}) checking value: {}".format(row,col,value))
    print("possible vals for row: {}".format(getPossibleValuesForRow(thePuzzle, row)))
    print("possible vals for col: {}".format(getPossibleValuesForCol(thePuzzle, col)))
    print("possible vals for grid/cell: {}".format(getPossibleValuesInGridForCell(thePuzzle,row,col)))

  if value in getPossibleValuesForRow(thePuzzle, row):
    if value in getPossibleValuesForCol(thePuzzle, col):
      if value in getPossibleValuesInGridForCell(thePuzzle,row,col):
        return True
  return False

# Helper to dump values to screen
def dumpDictOfValues(message,theDict):
  print(message)
  listOfKeys = theDict.keys()
  for theIdx in listOfKeys:
    print("[{}] - {}".format(theIdx,theDict[theIdx]))

# Get the grid number for a specific row/column
def getGridNumberForRowColumn(row,col):
  gridNumber = ((row//3) * 3) + (col//3) + 1
  return gridNumber


# Return a list that has the postions [row,col] of spots to be assigned in the puzzle
def getPuzzleOpenPositions(thePuzzle):
  listOfSpots = []
  for rowIdx in range(9):
    for colIdx in range(9):
      if thePuzzle[rowIdx][colIdx] == 0:
        listOfSpots.append([rowIdx,colIdx])
  return listOfSpots

# Return the starting row/column position for a given grid number, grids are
# numbered 1->9
def getStartOfRowColForSubGrid(subGridNumber):
  rowStart = (subGridNumber-1)//3 * 3
  colStart = (subGridNumber-1)%3 * 3
  return rowStart,colStart

# Return an array that has the values (1-9) that are not in the list passed in
def getValuesNotInList(list2Check):
  rtnValues = []
  for theValue in range(1,10):
    if theValue not in list2Check:
      rtnValues.append(theValue)
  return rtnValues

# Count how many times the numbers appear in the puzzle, each should only appear 9 times
# when it's solved
def initTimesUsed(theDict,thePuzzle):
  for val2Check in range(1,10):
    theDict[val2Check] = 0
    for rdx in range(9):
      for cdx in range(9):      
        if thePuzzle[rdx][cdx] == val2Check:
          theDict[val2Check] = theDict[val2Check] + 1
        
# Puzzle solved when all values have been used 9 times
def isSolved(theDict):
  for value in range(1,10):
    if theDict[value] < 9:
      return False
  return True

# Print out the dashed line in the matrix
def printLine():
  for iter in range(3): 
    print("|-------", end='')
  print("|")

# Show the number of times a given number appears in the puzzle
def showCountInPuzzle(theDict):
  for theValue in range(1,10):
    print("Value: {}  Times in puzzle: {}".format(theValue,theDict[theValue]))        

# Show the puzzle passed in
def showPuzzle(thePuzzle):
  rowIdx = -1

  for rowIter in range(3):
    printLine()
    for tempIdx in range(3):
      rowIdx = rowIdx + 1
      
      for cIdx in range(9):
        if (cIdx % 3) == 0:
          print("| ",end="")
        if thePuzzle[rowIdx][cIdx] == 0:
          print("  ",end="")
        else:
          print("{} ".format(thePuzzle[rowIdx][cIdx]),end="")
      print("|")
  printLine()

# UTILITIES TO GET PUZZLE VALUES
# ----------------------------------------------------------------
# Helper routine to get the values in a row or column 
def getValuesInRowOrColumn(thePuzzle, wantRow, rowPos, colPos):
  rtnValues = []
  for idx in range(9):
    if wantRow:
      theValue = thePuzzle[rowPos][colPos+idx]
    else:      
      theValue = thePuzzle[rowPos+idx][colPos]
    if theValue != 0:
      rtnValues.append(theValue)
  return rtnValues

# Get all column values
def getValuesForAllCols(thePuzzle):
  colValues = {}
  for cIdx in range(9):
    colValues[cIdx] = getValuesForCol(thePuzzle,cIdx)
  return colValues

# Get values for column
def getValuesForCol(thePuzzle,colPos):
  return getValuesInRowOrColumn(thePuzzle,False,0,colPos)

# Get values that need to be defined in the column
def getPossibleValuesForCol(thePuzzle, colPos):
  return getValuesNotInList(getValuesForCol(thePuzzle, colPos))

# Get all row values
def getValuesForAllRows(thePuzzle):
  rowValues = {}
  for rIdx in range(9):
    rowValues[rIdx] = getValuesForRow(thePuzzle,rIdx)
  return rowValues

# Get values for rows
def getValuesForRow(thePuzzle,rowPos):
  return getValuesInRowOrColumn(thePuzzle,True,rowPos,0)

# Get values that need to be defined in the row
def getPossibleValuesForRow(thePuzzle, rowPos):
  return getValuesNotInList(getValuesForRow(thePuzzle, rowPos))

# ----------------------------------------------------------------------------------------
# GRID routines (really called subgrids but I just call em grids here)
# ----------------------------------------------------------------------------------------
# Get the values for the grid passed in (numbered 1-9), this is all the values currently
# used in the grid returned as one list
def getValuesForGrid(thePuzzle,gridNumber):
  startRow, startCol = getStartOfRowColForSubGrid(gridNumber)
  rtnValues = []
  for rOffset in range(3):
    for cOffset in range(3):
      if thePuzzle[startRow+rOffset][startCol+cOffset] != 0:
        rtnValues.append(thePuzzle[startRow+rOffset][startCol+cOffset])
  return rtnValues

# Get the possibleGridCellValues for a specific cell (row/col)
def getPossibleValuesInGridForCell(thePuzzle,row,col):
  gridNumber = getGridNumberForRowColumn(row,col)
  possibleGridValues = getPossibleValuesForGrid(thePuzzle,gridNumber)
  rowMap = row % 3
  colMap = col % 3
  return possibleGridValues[rowMap][colMap]

# Returns a 3x3 list with each cell containing a list of possible numbers for that grid,
# note the list returned is indexed 0-2,0-2 so if the caller wants the real position they
# need to add the starting row/col coordinates to those values.
def getPossibleValuesForGrid(thePuzzle,gridNumber):
  possibilities = []
  startRow, startCol = getStartOfRowColForSubGrid(gridNumber)
  
  # Get all row/column values
  rowValues = {}
  columnValues = {}
  for offset in range(3):
    rowValues[startRow+offset] = getValuesForRow(thePuzzle,startRow+offset)
    columnValues[startCol+offset] = getValuesForCol(thePuzzle,startCol+offset)

  # Get all the possible values for the grid, those are the only we need to test
  possibleValues = getValuesNotInList(getValuesForGrid(thePuzzle,gridNumber))
  gridOfPossibleValues = []
  for rowOffset in range(3):
    gridOfPossibleValues.append([]) # Adds row
    for colOffset in range(3):
      gridOfPossibleValues[rowOffset].append([]) # Adds column which will also contain a list
      if thePuzzle[startRow+rowOffset][startCol+colOffset] == 0:
        for aValue in possibleValues:
          if aValue not in rowValues[startRow+rowOffset] and aValue not in columnValues[startCol+colOffset]:
            gridOfPossibleValues[rowOffset][colOffset].append(aValue)
  return gridOfPossibleValues

def inList1NotList2OrList3(list1,list2,list3):
  uniqVals = []
  for aValue in list1:
    if aValue not in list2 and aValue not in list3:
      uniqVals.append(aValue)
  return uniqVals

def getAllPossibleColValuesForGrid(gridOfPossibleValues,colNumber):
  allPossibleColValues = []
  for rowIdx in range(3):
    for aValue in gridOfPossibleValues[rowIdx][colNumber]:
      if aValue not in allPossibleColValues:
        allPossibleColValues.append(aValue)
  return allPossibleColValues

def getAllPossibleRowValuesForGrid(gridOfPossibleValues,rowNumber):
  allPossibleRowValues = []
  for colIdx in range(3):
    for aValue in gridOfPossibleValues[rowNumber][colIdx]:
      if aValue not in allPossibleRowValues:
        allPossibleRowValues.append(aValue)
  return allPossibleRowValues


# Return list that has the unique values for each row, these are the values that must be in that
# row because they aren't possible in any other row of the grid. The return list has three rows
# in it, they correspond to the gridOfPossibleValues passed in.
def getUniqueRowValues(gridOfPossibleValues):
  # Get all the row possible values
  tempList = []
  tempList.append(getAllPossibleRowValuesForGrid(gridOfPossibleValues,0))
  tempList.append(getAllPossibleRowValuesForGrid(gridOfPossibleValues,1))
  tempList.append(getAllPossibleRowValuesForGrid(gridOfPossibleValues,2))
  
  # Get unique list of values... we compare row0 to row1 and 2, then row1 to row2 and 0...
  uniqList = []
  uniqList.append(inList1NotList2OrList3(tempList[0],tempList[1],tempList[2]))
  uniqList.append(inList1NotList2OrList3(tempList[1],tempList[2],tempList[0]))
  uniqList.append(inList1NotList2OrList3(tempList[2],tempList[0],tempList[1]))
  return uniqList

# Get the unique values that are required for each column, see desc on getUniqueRowValues for more...
def getUniqueColumnValues(gridOfPossibleValues):
  # Get all the column possible values
  tempList = []
  tempList.append(getAllPossibleColValuesForGrid(gridOfPossibleValues,0))
  tempList.append(getAllPossibleColValuesForGrid(gridOfPossibleValues,1))
  tempList.append(getAllPossibleColValuesForGrid(gridOfPossibleValues,2))
  
  # Get unique list of values... we compare columns now (0 to 1/2, 1 to 2/0, 2 to 0/1)
  uniqList = []
  uniqList.append(inList1NotList2OrList3(tempList[0],tempList[1],tempList[2]))
  uniqList.append(inList1NotList2OrList3(tempList[1],tempList[2],tempList[0]))
  uniqList.append(inList1NotList2OrList3(tempList[2],tempList[0],tempList[1]))
  return uniqList

# Return list of values that only appear once in the grid, return list rows are a list that contain
# the row, column, value
def getAppearOnlyOnce(uniqueRowValues,uniqueColValues):
  uniqueGridValues = []
  for rIdx in range(3):
    for aValue in uniqueRowValues[rIdx]:
      for cIdx in range(3):
        if aValue in uniqueColValues[cIdx]:
          uniqueGridValues.append(list((rIdx,cIdx,aValue)))
  return uniqueGridValues

# ---------------------------------------------------------------------------------------------
# Routines for 'AllPossibleCellValues', the grid 9x9 where each cell is a list of all potential
# possible cell values.
# ---------------------------------------------------------------------------------------------
# Return 9x9x10 list, the 9x9 is the puzzle the last index is possible values for each cell
def getAllPossibleCellValues(thePuzzle):
  allPossibleCellValues = []
  for rowIdx in range(9):
    allPossibleCellValues.append([]) # Append row where each value is list
    for colIdx in range(9):
      allPossibleCellValues[rowIdx].append([]) # Append the column within the row
      for aValue in range(1,10):
        if cellPositionPossibleForValue(thePuzzle,rowIdx,colIdx,aValue):
          allPossibleCellValues[rowIdx][colIdx].append(aValue)
  return allPossibleCellValues

# Print all possible cell values
def printAllPossibleCellValues(allPossibleCellValues):
  print("All Possible Cell Values, listed by Grid")
  for gIdx in range(1,10):
    startRow, startCol = getStartOfRowColForSubGrid(gIdx)
    for rIdx in range(3):
      for cIdx in range(3):
        print("Grid:{} ({},{}):{} ".format(gIdx,startRow+rIdx,startCol+cIdx,allPossibleCellValues[startRow+rIdx][startCol+cIdx]),end='')
      print()

# Print out cells with only 1 value
def printCellsWithOnly1Value(allPossibleCellValues):
  print("Cells with only 1 value below...")
  for rowIdx in range(9):
    for colIdx in range(9):
      if len(allPossibleCellValues[rowIdx][colIdx]) == 1:
        print(" ({},{}):{} ".format(rowIdx,colIdx,allPossibleCellValues[rowIdx][colIdx][0]),end='')
    print()


# ----------------------------------------------------------------------------------------
# MAINLINE Testing
# ----------------------------------------------------------------------------------------
if __name__ == "__main__":
  thePuzzle = getPuzzle()
  # thePuzzle = getEmptyPuzzle()

  showPuzzle(thePuzzle)

  # Test getting row or column values
  if 1 == 0:
    print("Row values")
    for rdx in range(9):
      print(getValuesForRow(thePuzzle,rdx))
    
    print("\nColumn values")
    for cdx in range(9):
      print(getValuesForCol(thePuzzle,cdx))

  # Test getting all row/col Values
  if 1 == 0:
    temp = getValuesForAllRows(thePuzzle)
    print("All rowValues: {}".format(temp))
    
    temp = getValuesForAllCols(thePuzzle)
    print("All colValues: {}".format(temp))

  # Test getting values in the grids
  if 1 == 0:
    for gridNo in range(1,10):
      print("Grid: {} - {}".format(gridNo,getValuesForGrid(thePuzzle,gridNo)))

  # Test getting list of values not in another list
  if 1 == 0:
    colValues = getValuesForCol(thePuzzle,1)
    valuesNotInList = getValuesNotInList(colValues)
    print("Col values: {}".format(colValues))
    print("Values not in list: {}".format(valuesNotInList))

  # Get grid values and list of numbers needed for grid
  if 1 == 0:
    grid5Values = getValuesForGrid(thePuzzle, 5)
    needInGrid = getValuesNotInList(grid5Values)
    print("Grid: {}, values: {} needed values: {}".format(5,grid5Values,needInGrid))

  # Get possible values for grid
  if 1 == 1:
    grid2Test = 9
    row2Test = 7 # This should be in the grid above
    col2Test = 7
    possibleVals4Grid = getPossibleValuesForGrid(thePuzzle,grid2Test)

    print("Possible values for grid: {}".format(possibleVals4Grid))

    print("Unique rowValues: {}".format(getUniqueRowValues(possibleVals4Grid)))
    print("Unique colValues: {}".format(getUniqueColumnValues(possibleVals4Grid)))

    possCellVals = getPossibleValuesInGridForCell(thePuzzle,row2Test,col2Test)
    print("possible cellvalues in grid:{} for puzzle pos:({},{}) are: {}".format(grid2Test,row2Test,col2Test,possCellVals))

    uniqGridValues = getAppearOnlyOnce(getUniqueRowValues(possibleVals4Grid),getUniqueColumnValues(possibleVals4Grid))
    print("Appear only once in grid: {}".format(uniqGridValues))
    for aRow in uniqGridValues:
      print("({},{}): {}".format(aRow[0],aRow[1],aRow[2]))

  if 1 == 0:
    allPossibleCellValues = getAllPossibleCellValues(thePuzzle)
    print("cell values for: ({},{}): {}".format(7,7,allPossibleCellValues[7][7]))

    printCellsWithOnly1Value(allPossibleCellValues)
    # Remove unique row/col values in grid from the same row outside the grid

    didRemove = True
    while didRemove:           
      didRemove = False

      for gridIdx in range(1,10):
        startRow, startCol = getStartOfRowColForSubGrid(gridIdx)
        gridVals      = getPossibleValuesForGrid(thePuzzle,gridIdx)
        uniqRowValues = getUniqueRowValues(gridVals)
        uniqColValues = getUniqueColumnValues(gridVals)

        if 1 == 1:
          print("Grid:{} uniqueRow:{}  uniqueCol: {}".format(gridIdx,uniqRowValues,uniqColValues))
      
        # Check 3 positions
        for idx in range(3):
          # Remove the row values that are unique from the same row (outside grid)
          for cIdx in range(9): 
            if cIdx < startCol or cIdx >= startCol+3: # Outside column range where grid exists
              for aValue in uniqRowValues[idx]: # unique grid row values
                if aValue in allPossibleCellValues[startRow+idx][cIdx]:
                  allPossibleCellValues[startRow+idx][cIdx].remove(aValue)
                  print("Row removed value: {} from ({},{})".format(aValue,startRow+idx,cIdx))
                  didRemove = True

          # Now remove the column values that are unique (outside grid)
          for rIdx in range(9): 
            if rIdx < startRow or rIdx >= startRow+3: # Outside row range where grid exists
              for aValue in uniqColValues[idx]: # unique grid row values
                if aValue in allPossibleCellValues[rIdx][startCol+idx]:
                  allPossibleCellValues[rIdx][startCol+idx].remove(aValue)
                  print("Col removed value: {} from ({},{})".format(aValue,rIdx,startCol+idx))
                  didRemove = True
      
      if didRemove:
        print("**** Starting pass again of removing..")

    printCellsWithOnly1Value(allPossibleCellValues)

    # 

  # Test grid number
  if 1 == 0:
    somePuzzle = []
    for rowIdx in range(9):
      somePuzzle.append([])
      for colIdx in range(9):
        somePuzzle[rowIdx].append(getGridNumberForRowColumn(rowIdx,colIdx))
      
    showPuzzle(somePuzzle)

  # Test getting puzzle open positions
  if 1 == 0:
    puzzlePos2Assign = getPuzzleOpenPositions(thePuzzle)
    print("Open Spots: {}".format(puzzlePos2Assign))
  
