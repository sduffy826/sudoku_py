
import sys
import os.path

import sudokuUtils as utils
totalCalls = 0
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

def initBad():
  puzzle = [[7,9,0,4,6,0,0,0,8],
            [0,4,6,0,0,0,0,9,5],
            [2,0,0,1,0,8,0,7,6],
            [0,5,0,8,1,6,3,0,0],
            [0,0,7,0,3,0,0,4,0],
            [0,0,0,0,5,0,8,6,9],
            [1,0,0,9,8,0,7,0,0],
            [9,2,3,5,1,0,0,0,0],
            [5,1,0,6,0,3,9,0,0]]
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

# Solve the puzzle recursively, pass the puzzle, the array of open spots, the index of the open spot being looked
# at and the value we want to test
def solvePuzzle(thePuzzle, openSpots, idxOfOpenSpot, value2Test):
  global totalCalls
  totalCalls = totalCalls + 1

  if value2Test > 9:
    return False
  
  if idxOfOpenSpot < 2 and 1 == 0: # Debugging
    print("openSpots: {}".format(openSpots))
    print("idxOfOpenSpot: {} value2Test: {}".format(idxOfOpenSpot, value2Test))
  
  if idxOfOpenSpot >= len(openSpots): # Solution :)
    return True
  else:
    rdx = openSpots[idxOfOpenSpot][0]
    cdx = openSpots[idxOfOpenSpot][1]
    if idxOfOpenSpot < 2 and 1 == 0: # Debugging
      print("row/col: ({},{}), value2Test: {}".format(rdx,cdx,value2Test))
    if utils.cellPositionPossibleForValue(thePuzzle,rdx,cdx,value2Test): # Good spot, test the next one
      thePuzzle[rdx][cdx] = value2Test
      if solvePuzzle(thePuzzle,openSpots,idxOfOpenSpot+1,1) == False:
        if 1 == 0: # Debugging
          print("Couldn't find solution with value: {} at ({},{}), trying next one".format(value2Test,rdx,cdx))
        thePuzzle[rdx][cdx] = 0
        return solvePuzzle(thePuzzle,openSpots,idxOfOpenSpot,value2Test+1)
      else:
        return True
    else:
      return solvePuzzle(thePuzzle,openSpots,idxOfOpenSpot,value2Test+1) # Wasn't a good spot and more to try, call again

# --------------------------------------------------------------------------------------------------------------------------
# Mainline
def main():
  # Generic... show args
  print("Number of arguments: {0}".format(len(sys.argv)))
  for idx in range(len(sys.argv)):
    print("Idx: {0}  Value: {1}".format(idx,sys.argv[idx]))

  # thePuzzle = initMedium()
  thePuzzle = initHard()
  # thePuzzle = initMaster()
  # thePuzzle = initEasy2()
  # thePuzzle = initBad()
  # thePuzzle = initMedium2()
  utils.showPuzzle(thePuzzle)
  
  listOfOpenSpots = utils.getPuzzleOpenPositions(thePuzzle)
  if solvePuzzle(thePuzzle,listOfOpenSpots,0,1):
    print("SUCCESS!!!")
  else:
    print("Could not find a solution to the puzzle")
  utils.showPuzzle(thePuzzle)

  print("Total calls: {:,}".format(totalCalls))
if __name__ == "__main__":
  main()