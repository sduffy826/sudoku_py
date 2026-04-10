
import sys
import os.path

import sudokuUtils as utils

# I N I T   P U Z Z L E S
# ------------------------------------------------------------------------------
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

def initEasy2():
  puzzle = [[7,9,0,4,6,0,0,0,8],
            [0,4,6,0,0,0,0,9,5],
            [2,0,0,1,0,8,0,7,6],
            [0,5,0,8,1,6,3,0,0],
            [0,0,7,0,3,0,0,4,0],
            [0,0,0,0,5,0,8,6,9],
            [1,0,0,9,8,0,7,0,0],
            [9,2,3,5,0,0,0,0,0],
            [5,0,0,6,0,3,9,0,0]]
  return puzzle

def initMedium():
  puzzle = [[8,4,0,3,0,0,0,0,1],
            [0,0,0,8,4,0,0,2,0],
            [0,0,0,0,2,0,0,5,0],
            [0,0,1,0,0,0,0,7,0],
            [5,2,0,0,3,0,0,0,0],
            [0,0,8,0,0,9,0,0,6],
            [0,0,0,1,0,0,0,8,0],
            [0,7,0,5,0,8,0,0,0],
            [0,0,0,0,0,0,0,0,2]]
  return puzzle

def initMedium2():
  puzzle = [[0,0,0,1,0,4,2,0,8],
            [0,0,0,0,0,8,0,0,0],
            [0,0,0,0,5,0,6,0,0],
            [0,0,0,2,8,0,0,0,7],
            [0,0,4,7,0,0,9,3,0],
            [9,0,0,0,0,1,0,0,0],
            [0,9,0,0,4,0,0,0,0],
            [5,0,0,0,0,0,0,8,4],
            [0,3,0,0,0,2,0,7,0]]
  return puzzle

def initHard():
  puzzle = [[0,3,6,4,0,0,0,0,0],
            [0,0,0,0,5,0,0,9,0],
            [1,0,0,0,0,9,0,0,8],
            [0,0,2,0,0,0,5,0,0],
            [0,0,5,0,0,0,3,6,0],
            [3,0,0,0,0,6,0,4,0],
            [0,0,8,0,1,0,0,0,0],
            [0,0,0,2,0,0,0,7,1],
            [0,6,0,0,0,4,0,0,0]]
  return puzzle

def initMaster():
  puzzle = [[0,0,7,4,0,0,0,0,0],
            [1,0,0,0,0,0,0,0,7],
            [0,0,0,9,0,0,0,8,0],
            [0,0,0,0,0,0,0,9,8],
            [0,4,0,0,6,5,0,3,0],
            [3,0,8,0,2,0,0,0,0],
            [4,0,0,0,0,0,0,0,0],
            [2,0,0,5,0,0,3,0,0],
            [0,0,1,7,0,3,0,5,0]]
  return puzzle

# M E A T   O F   T H E   S O L U T I O N
def updatePuzzle(thePuzzle, allPossibleCellValues):
  didUpdate = False
  for row in range(9):
    for col in range(9):
      if len(allPossibleCellValues[row][col]) == 1:
        thePuzzle[row][col] = allPossibleCellValues[row][col][0]
        didUpdate = True
  return didUpdate

# ------------------------------------------------------------------------------
def solvePuzzle(thePuzzle):
  allPossibleCellValues = utils.getAllPossibleCellValues(thePuzzle)
   
  # utils.printCellsWithOnly1Value(allPossibleCellValues)

  # Remove unique row/col values in grid from the same row outside the grid
  didRemove       = True
  didUpdatePuzzle = False
  while didRemove or didUpdatePuzzle:           
    didRemove = False

    # For each grid:
    # - get rows and columns that have unique values
    # - if a value is defined in the unique row and a unique column then it's the only possible position for
    #     that value so set the appropriate value 
    # - for each grid row of unique values
    #   -  remove that value from the same row in the other grids (pos < gridStartCol | pos >= gridStartCol + 3)
    # - for each grid column of unique values
    #   -  remove that value from the same column outside that grid (pos < gridStartRow | pos >= gridStartRow + 3)
    # Note if we removed values from the list of possible values or updated the puzzle we'll do this process again (cause
    #  doing either of those things could identify new unique values)
    for gridIdx in range(1,10):
      startRow, startCol = utils.getStartOfRowColForSubGrid(gridIdx)
      gridVals      = utils.getPossibleValuesForGrid(thePuzzle,gridIdx)
      uniqRowValues = utils.getUniqueRowValues(gridVals)
      uniqColValues = utils.getUniqueColumnValues(gridVals)

      # Get the values that only appear once in the grid... we can assign them
      appearOnlyOnceInGrid = utils.getAppearOnlyOnce(uniqRowValues,uniqColValues)
      for aRow in appearOnlyOnceInGrid:
        rIdx = aRow[0]
        cIdx = aRow[1]
        aValue = aRow[2]
        print('rIdx: {} cIdx: {} aValue: {}'.format(rIdx,cIdx,aValue))
        aValueAsList = [ aValue ]

        if allPossibleCellValues[startRow+rIdx][startCol+cIdx] != aValueAsList:
          print("Assigned unique grid value: {} to ({},{})".format(aValue,startRow+rIdx,startCol+cIdx))
          allPossibleCellValues[startRow+rIdx][startCol+cIdx] = aValueAsList
          didRemove = True

      if 1 == 0:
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
    else:
      didUpdatePuzzle = updatePuzzle(thePuzzle,allPossibleCellValues)
      allPossibleCellValues = utils.getAllPossibleCellValues(thePuzzle)

  # Done, print all the possible cell values remaining... should be empty if the puzzle is solved
  utils.printAllPossibleCellValues(allPossibleCellValues)

# Mainline
def main():
  # Generic... show args
  print("Number of arguments: {0}".format(len(sys.argv)))
  for idx in range(len(sys.argv)):
    print("Idx: {0}  Value: {1}".format(idx,sys.argv[idx]))

  # thePuzzle = initMedium()
  # thePuzzle = initHard()
  # thePuzzle = initMaster()
  # thePuzzle = initEasy2()
  thePuzzle = initMedium2()
  utils.showPuzzle(thePuzzle)
  
  #poss4Grid = utils.getPossibleValuesForGrid(thePuzzle,1)
  #print("Poss for grid {}".format(poss4Grid))
  solvePuzzle(thePuzzle)
  utils.showPuzzle(thePuzzle)

if __name__ == "__main__":
  main()