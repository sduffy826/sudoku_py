
import sys
import os.path
import glob
import datetime
import math

import sudokuUtils as utils
import archivedCode as archived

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

# M E A T   O F   T H E   S O L U T I O N
# ------------------------------------------------------------------------------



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
      if utils.cellPositionPossibleForValue(thePuzzle,thePosition,idx,value):
      # if archived.sudoku_cellPositionIsGood(thePuzzle,thePosition,idx,value):
        saveR    = thePosition
        saveC    = idx
        theCount = theCount + 1
    else:      
      if utils.cellPositionPossibleForValue(thePuzzle,idx,thePosition,value):
      # if archived.sudoku_cellPositionIsGood(thePuzzle,idx,thePosition,value):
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
      if utils.isSolved(theDict):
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
  utils.showPuzzle(thePuzzle)

  # Define dictionary that has counts then call routines to calc counts and show starting puzzle.
  cntInPuzzle = {}
  utils.initTimesUsed(cntInPuzzle,thePuzzle)
  utils.showCountInPuzzle(cntInPuzzle)

  # numSpots, rowPos, colPos = possibleSpots(thePuzzle,True,0,1)
  # print("numSpots:{}, rowPos:{}, colPos:{}".format(numSpots,rowPos,colPos))

  solvePuzzle(cntInPuzzle,thePuzzle)
  utils.showPuzzle(thePuzzle)

if __name__ == "__main__":
  main()