

DEBUG = True
DEBUGCP = False  # Debug cellPositionIsGood
DEBUGPS = False  # Debug possibleSpots
DEBUGCPG = True # Debug cellPositionIsGood Grid logic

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

def dumpAvail(theGrid):
  for rdx in range(9):   
    for cdx in range(9):
       print("({},{}) -".format(rdx,cdx),end='')
       for bdx in range(1,10):
         if theGrid[rdx][cdx][bdx] == True:
           print(" {}".format(bdx),end='')
       print()
    print()

def dumpAvail2(theGrid):
  for rdx in range(9):   
    for cdx in range(9):
       print("({},{}) - {}".format(rdx,cdx,theGrid[rdx][cdx]))


def dumpGrid(grd,dlm):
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
  colValues = [falses, falses, falses, falses, falses, falses, falses, falses, falses]
  rowValues = [colValues, colValues, colValues, colValues, colValues, colValues, colValues, colValues, colValues]
  return rowValues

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

# Set the grid positions based on the puzzle
def setGridForPuzzle(theGrid,thePuzzle):
  for value in range(1,10):
    for row in range(9):
      for col in range(9):
        if cellPositionIsGood(thePuzzle,row,col,value) == True:          
          theGrid[row][col][value] = True
          theGrid[row][col][0] = theGrid[row][col][0] + 1
          if row == 0:
            print('row:{} col:{} value:{}'.format(row,col,value))
            dumpAvail2(theGrid)

def main():
  theGrid = gridInit()
  thePuzzle = initEasy()
  dumpAvail2(theGrid)
  
  # setGridForPuzzle(theGrid,thePuzzle)
  # dumpAvail(theGrid)

if __name__ == "__main__":
  main()          
                                                       