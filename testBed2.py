
import copy
import sudokuUtils as utils

DEBUG = True
DEBUGCP = False  # Debug cellPositionIsGood
DEBUGPS = False  # Debug possibleSpots
DEBUGCPG = True # Debug cellPositionIsGood Grid logic
DEBUGSUBGRID = True
DEBUGSTRIP = True

def initEasy():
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

# Show the and the possible values for each row/column, this is more readable... it has things like
#  (0,2) - 1 5 7  which means that row 0, col 2 can have values of 1 or 5 or 7
# -------------------------------------------------------------------------------------------------
def dumpGridReadable(theGrid):
  for rdx in range(9):   
    for cdx in range(9):
       print("({},{}) -".format(rdx,cdx),end='')
       for bdx in range(1,10):
         if theGrid[rdx][cdx][bdx] == True:
           print(" {}".format(bdx),end='')
       print()
    print()

# Dump out the raw grid values... every row/column and there array with count, boolean, boolean...
# ------------------------------------------------------------------------------------------------
def dumpGridRaw(theGrid):
  for rdx in range(9):   
    for cdx in range(9):
       print("({},{}) - {}".format(rdx,cdx,theGrid[rdx][cdx]))

# Return a 9x9 array where each cell is an array of booleans representing whether the index is available at that spot, the
# 0 position in that array is the number of numbers 
def gridInit():  
  falses = [0, False, False, False, False, False, False, False, False, False]
  tempArray = []
  for rdx in range(9):
    tempArray.append([])
    for cdx in range(9):
      tempArray[rdx].append(copy.deepcopy(falses))
  return tempArray

# Return the starting row/column position for a given grid number
def getStartOfRowColForSubGrid(subGridNumber):
  rowStart = (subGridNumber-1)//3 * 3
  colStart = (subGridNumber-1)%3 * 3
  return rowStart,colStart

# Return the values for all columns
def getAllColumnValues(thePuzzle):
  colValues = {}
  for colIdx in range(9):
     colValues[colIdx] = []
     for rowIdx in range(9):
       if thePuzzle[rowIdx][colIdx] != 0:
         colValues[colIdx].append(thePuzzle[rowIdx][colIdx])

  return colValues

# Return the values for all rows
def getAllRowValues(thePuzzle):
  rowValues = {}
  for rowIdx in range(9):
     rowValues[rowIdx] = []
     for colIdx in range(9):
       if thePuzzle[rowIdx][colIdx] != 0:
         rowValues[rowIdx].append(thePuzzle[rowIdx][colIdx])
  return rowValues

# ========================================================================================================================





# =================================================================
# Helper to dump values to screen
def dumpDictOfValues(message,theDict):
  print(message)
  listOfKeys = theDict.keys()
  for theIdx in listOfKeys:
    print("[{}] - {}".format(theIdx,theDict[theIdx]))

# Mainline  
def main():
  theGrid = gridInit()
  thePuzzle = initEasy()
  utils.showPuzzle(thePuzzle)
  
  # Test getting all row/col values
  if 1 == 1: 
    columnValues = getAllColumnValues(thePuzzle)
    print(columnValues)
    dumpDictOfValues("Column values",columnValues)
    rowValues =  getAllRowValues(thePuzzle)
    dumpDictOfValues("Row values",rowValues)


  # setGridForPuzzle(theGrid,thePuzzle)
  # dumpGridReadable(theGrid)

  dumpGridReadable(theGrid)


if __name__ == "__main__":
  main()          
                                                       