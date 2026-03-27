
import sys
import os.path
import glob
import datetime
import math

DEBUG = True
DEBUGCP = False  # Debug cellPositionIsGood
DEBUGPS = False  # Debug possibleSpots
DEBUGCPG = False # Debug cellPositionIsGood Grid logic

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

# U T I L I T Y   F U N C T I O N S
# ------------------------------------------------------------------------------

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

# M E A T   O F   T H E   S O L U T I O N
# ------------------------------------------------------------------------------

# Return true if the cell position is good for a given 'value', it does this by:
#   Making sure the position passed in is available to be assigned (contains 0)
#   Making sure the 'value' doesn't already appear in the row or column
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
      if DEBUGCPG:
        print("cellPositionIsGood grid check: {},{}".format(startRow+rdx,startCol+cdx,thePuzzle[startRow+rdx][startCol+cdx]))
      if thePuzzle[startRow+rdx][startCol+cdx] == value:
        if DEBUGCP:
          print("cellgodd found in grid: {},{}".format(startRow+rdx,startCol+cdx))
        return False
        
  if DEBUGCP:
    print("cellPositionIsGood returns true")
  
  return True

# Return the number of times the number (value) can be put in the
# row or column (specified by thePosition)... (i.e. if wanted to check
# the second row then pass args: puzzle,True,1,value2Test)
def possibleSpots(thePuzzle,checkingRow,thePosition,value):
  theCount = 0
  # save the row/col that's good
  saveR = 0
  saveC = 0

  for idx in range(9):
    if checkingRow:
      if cellPositionIsGood(thePuzzle,thePosition,idx,value):
        saveR    = thePosition
        saveC    = idx
        theCount = theCount + 1
    else:      
      if cellPositionIsGood(thePuzzle,idx,thePosition,value):
        saveR    = idx
        saveC    = thePosition
        theCount = theCount + 1

  if DEBUGPS:
    print("PossibleSpots: rowCheck:{}, pos:{}, value:{}, cnt:{}, pos:{},{}".format(checkingRow,thePosition,value,theCount,saveR,saveC))
  return theCount, saveR, saveC

# Solve the puzzle passed in
# --------------------------
def solvePuzzle(theDict,thePuzzle):
  gotNumber   = False
  value2Check = 1
  while value2Check < 10:
    rowCheck = True
    for iter in range(2): # Check row first then columns
      for indecy in range(9):
        # Get number of positions that 'value2Check' can appear in a row or column, if it returns 1 then
        # we know it's the only possible spot and the routine returns that position as well.
        numSpots, rowPos, colPos = possibleSpots(thePuzzle,rowCheck,indecy,value2Check)
        if numSpots == 1:
          thePuzzle[rowPos][colPos] = value2Check
          theDict[value2Check] = theDict[value2Check] + 1
          gotNumber = True
          if DEBUG:
            print("Value:{} assigned:{},{} rowCheck:{}".format(value2Check,rowPos,colPos,rowCheck))
          break

      if gotNumber:
        break
      
      rowCheck = False
    
    # If didn't get a number the check the next value, otherwise start over 
    if gotNumber == False:
      value2Check = value2Check + 1
    else:
      value2Check = 1
      if isSolved(theDict):
        print("SOLVED")
        value2Check = 11
      gotNumber = False
    
  print("Done with solvePuzzle")
  
# Mainline
def main():
  # Generic... show args
  print("Number of arguments: {0}".format(len(sys.argv)))
  for idx in range(len(sys.argv)):
    print("Idx: {0}  Value: {1}".format(idx,sys.argv[idx]))

  # thePuzzle = initMaster()
  thePuzzle = initEasy2()
  showPuzzle(thePuzzle)

  # Define dictionary that has counts then call routines to calc counts and show starting puzzle.
  cntInPuzzle = {}
  initTimesUsed(cntInPuzzle,thePuzzle)
  showCountInPuzzle(cntInPuzzle)

  # numSpots, rowPos, colPos = possibleSpots(thePuzzle,True,0,1)
  # print("numSpots:{}, rowPos:{}, colPos:{}".format(numSpots,rowPos,colPos))

  solvePuzzle(cntInPuzzle,thePuzzle)
  showPuzzle(thePuzzle)

if __name__ == "__main__":
  main()