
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

# Play code... only left for ref
def dumpOldGrid(grd,dlm):
  if isinstance(grd,list):
    rows = len(grd)    
    for rdx in range(rows):
      print("{}{}".format(dlm,rdx),end='')
      dumpGrid(grd[rdx],dlm+"  ")
  else:
    print()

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

#   Making sure the 'value' isn't in another position in the 3x3 grid for the position
def cellPositionIsGood(thePuzzle,row,col,value):
  if DEBUGCP:
    print("cellPositionIsGood: {},{} val:{}".format(row,col,value))

  if thePuzzle[row][col] != 0: 
    return False

  # Check the 'row'
  for tdx in range(9):
    if thePuzzle[row][tdx] == value:
      if DEBUGCP:
        print("cellPositionIsGood found at: {},{} val:{}".format(row,tdx,thePuzzle[row][tdx]))
      return False
  
  # Check the column 'col'
  for tdx in range(9):
    if thePuzzle[tdx][col] == value:
      if DEBUGCP:
        print("cellPositionIsGood(2) found at: {},{} val:{}".format(tdx,col,thePuzzle[tdx][col]))
      return False
        
  # Now check that the value isn't already in the grid
  startRow = (row // 3) * 3
  startCol = (col // 3) * 3
  for rdx in range(3):
    for cdx in range(3):
      if thePuzzle[startRow+rdx][startCol+cdx] == value:
        if DEBUGCP:
          print("cellgood(3) found in grid: ({},{}) value:{}".format(startRow+rdx,startCol+cdx,value))
        return False
        
  if DEBUGCPG and row == 0:
    print("cellPositionIsGood returns true: row:{} col:{} value:{}".format(row,col,value))
  
  return True

# Set the grid positions based on the puzzle passed in
def setGridForPuzzle(theGrid,thePuzzle):
  for value in range(1,10):  # 10
    for row in range(9):
      for col in range(9):
        if cellPositionIsGood(thePuzzle,row,col,value) == True:          
          theGrid[row][col][value] = True
          theGrid[row][col][0] = theGrid[row][col][0] + 1
          # if row == 0:
          #   print('row:{} col:{} value:{}'.format(row,col,value))
            
# Return the starting row/column position for a given grid number
def getStartOfRowColForSubGrid(subGridNumber):
  rowStart = (subGridNumber-1)//3 * 3
  colStart = (subGridNumber-1)%3 * 3
  return rowStart,colStart

# Get the unique values, we compare array[startIndecy] to the next two positions and vica-versa
def uniqueValues(startIndecy,listOfValues):
  pos2Compare = [[startIndecy, startIndecy+1, startIndecy+2],
                 [startIndecy+1, startIndecy+2, startIndecy],
                 [startIndecy+2, startIndecy, startIndecy+1]]
  
  uniqueValues = {}
  for idx in range(3):
    thePos1 = pos2Compare[idx][0]
    thePos2 = pos2Compare[idx][1]
    thePos3 = pos2Compare[idx][2]
    uniqueValues[thePos1] = []    
    for theValue in listOfValues[thePos1]:
      if theValue not in listOfValues[thePos2] and theValue not in listOfValues[thePos3]:
        if theValue not in uniqueValues[thePos1]:
          uniqueValues[thePos1].append(theValue) 

  return uniqueValues


# Get the rows or cols to compare for grid
def getSubGridRowColValues(subGridNumber,gridOfAllNumbers):
  startRowPos, startColPos = getStartOfRowColForSubGrid(subGridNumber)
  rowValues = {}
  colValues = {}
  for rowOffset in range(3):
    rowPos = rowOffset + startRowPos
    rowValues[rowPos] = []
    for collOffset in range(3):
      colPos = collOffset + startColPos
      if rowOffset == 0: # First time seeing column
        colValues[colPos] = []
      
      for gridIdx in range(1,10):
        if gridOfAllNumbers[rowPos][colPos][gridIdx]:
          rowValues[rowPos].append(gridIdx)
          colValues[colPos].append(gridIdx)
          
  if DEBUGSUBGRID:
    print("DebugSubGrid starting at:({},{})".format(startRowPos,startColPos))
    for offset in range(3):
      rowPos = offset + startRowPos
      print("row: {}  values:{}".format(rowPos,rowValues[rowPos]))
    
    uniqueVals = uniqueValues(startRowPos,rowValues)
    for offset in range(3):
      rowPos = offset + startRowPos
      print("row: {}  unique values:{}".format(rowPos,uniqueVals[rowPos]))

    stripUniqueValues(True,startRowPos,startColPos,uniqueVals,gridOfAllNumbers)

    print()
    for offset in range(3):
      colPos = offset + startColPos
      print("col: {}  values:{}".format(colPos,colValues[colPos]))
    
    uniqueVals = uniqueValues(startColPos,colValues)
    for offset in range(3):
      colPos = offset + startColPos
      print("col: {}  unique values:{}".format(colPos,uniqueVals[colPos]))
    stripUniqueValues(False,startRowPos,startColPos,uniqueVals,gridOfAllNumbers)

    

# Remove the values identified in 'values' from the grid, the values argument
# is a dictionary that contains the unique values available for a given row/col.
# the rowOrientation is a boolean to identify if values are unique to row or col (True=row)
# startRow/startCol is the start of the grid that was processed, these values are also
# the values offsets, ex if startRow=3, startCol=3 then that represents the start of grid 4
# and if we're processing a row then we get values[3], values[4] and values[5]; we
# look at the values[4] and remove each number from theGrid[4][col<3 or col>5]... I know
# it's confusing but we're trying to update theGrid to limit the number of values that
# can be assigned, so that we can determine the distinct value for a given row/col
def stripUniqueValues(rowOrientation,startRow,startCol,values,theGrid):
  rowRange = range(startRow,startRow+3)
  colRange = range(startCol,startCol+3)
  if rowOrientation:
    for rdx in rowRange:
      for theValue in values[rdx]:
        for cdx in range(9):
          if cdx not in colRange: # Don't strip from column range
            if theGrid[rdx][cdx][theValue]: # Value can be set
              if DEBUGSTRIP:
                print("removed:{} from:({},{})".format(theValue,rdx,cdx))
              theGrid[rdx][cdx][theValue] = False # Remove it from being available
              theGrid[rdx][cdx][0] = theGrid[rdx][cdx][0] - 1 # Decrement count of numbers permissable
  else:
    for cdx in colRange:
      for theValue in values[cdx]:
        for rdx in range(9):
          if rdx not in rowRange: # Don't strip from row range
            if theGrid[rdx][cdx][theValue]: # Value can be set
              if DEBUGSTRIP:
                print("removed:{} from:({},{})".format(theValue,rdx,cdx))
              theGrid[rdx][cdx][theValue] = False # Remove it from being available
              theGrid[rdx][cdx][0] = theGrid[rdx][cdx][0] - 1 # Decrement count of numbers permissable
  

# Get all the possible numbers for 
def gridColumnOnly(subGridNumber,gridOfAllNumbers):
  rdx, cdx = getStartOfRowColForSubGrid(subGridNumber)
  # Array holds positions to compare and the next two to compare to
  rowPositionsToCompare = [[rdx,rdx+1,rdx+2], [rdx+1,rdx+2,rdx], [rdx+2,rdx,rdx+1]]
  colPositionsToCompare = [[cdx,cdx+1,cdx+2], [cdx+1,cdx+2,cdx], [cdx+2,cdx,cdx+1]]
  
  # Get all the column values
  vals = {}
  for cidx in range(3):
    colPos = colPositionsToCompare[cidx][0]
    vals[colPos] = []
    for ridx in range(3):
      rowPos = rdx + ridx
      for gridIdx in range(1,10):
        if gridOfAllNumbers[rowPos][colPos][gridIdx]:
          vals[colPos].append(gridIdx) 

    print("Possible grid col values for col:{} are:{}".format(colPos,vals[colPos]))

  # Now you want identify those values that only exist in one column, those values are to 
  # removed from all other rows outside the grid (for that column)
  uniqueColValues = {}
  colIndecies = []
  for cidx in range(3):
    colPos = colPositionsToCompare[cidx][0]
    colPos2 = colPositionsToCompare[cidx][1]
    colPos3 = colPositionsToCompare[cidx][2]
    uniqueColValues[colPos] = []
    colIndecies.append(colPos)
    for theValue in vals[colPos]:
      if theValue not in vals[colPos2] and theValue not in vals[colPos3]:
        uniqueColValues[colPos].append(theValue)

  # Should change this so that it removes all occurrences of the col values in the rows that are not
  # in the current grid...
  return colIndecies, uniqueColValues

def subGridExclusions(theGrid,grid2Check):
 print('')


def main():
  theGrid = gridInit()
  thePuzzle = initEasy()
  
  setGridForPuzzle(theGrid,thePuzzle)
  dumpGridReadable(theGrid)

  # Want to test the getStartOfRowColForSubGrid
  if 1 == 0: 
    for gridNumber in range(1,10):
      r, c = getStartOfRowColForSubGrid(gridNumber)
      print("Grid:{}  row/col:({},{})".format(gridNumber,r,c))

  utils.showPuzzle(thePuzzle)
  print("getGridColumnOnly for grid 5")
  theColIndecies, uniqColValuesForGrid = gridColumnOnly(5,theGrid)
  print(theColIndecies)
  print()
  print(uniqColValuesForGrid)

  print("getSubGridRowColValues")
  for gridNumber in range(1,10):
    getSubGridRowColValues(gridNumber,theGrid)
  dumpGridReadable(theGrid)


if __name__ == "__main__":
  main()          
                                                       