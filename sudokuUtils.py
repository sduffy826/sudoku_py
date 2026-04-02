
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
# Return the starting row/column position for a given grid number, grids are
# numbered 1->9
def getStartOfRowColForSubGrid(subGridNumber):
  rowStart = (subGridNumber-1)//3 * 3
  colStart = (subGridNumber-1)%3 * 3
  return rowStart,colStart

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

# UTILITIES TO GET VALUES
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

# Get values for column
def getValuesForCol(thePuzzle,colPos):
  return getValuesInRowOrColumn(thePuzzle,False,0,colPos)

# Get values for rows
def getValuesForRow(thePuzzle,rowPos):
  return getValuesInRowOrColumn(thePuzzle,True,rowPos,0)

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

# Returns a 3x3 list with each cell containing a list of possible numbers for that grid
##### NOT DONE YET
def getPossibleValuesForGrid(thePuzzle,gridNumber):
  possibilities = {}
  startRow, startCol = getStartOfRowColForSubGrid(gridNumber)
  

# Return an array that has the values (1-9) that are not in the list passed in
def getValuesNotInList(list2Check):
  rtnValues = []
  for theValue in range(1,10):
    if theValue not in list2Check:
      rtnValues.append(theValue)
  return rtnValues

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
  if 1 == 1:
    grid5Values = getValuesForGrid(thePuzzle, 5)
    needInGrid = getValuesNotInList(grid5Values)
    print("Grid: {}, values: {} needed values: {}".format(5,grid5Values,needInGrid))