DEBUG = True
DEBUGCP = False  # Debug cellPositionIsGood
DEBUGPS = False  # Debug possibleSpots
DEBUGCPG = False # Debug cellPositionIsGood Grid logic

# From testBed.py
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

# From sudoku.py
# Return true if the cell position is good for a given 'value', it does this by:
#   Making sure the position passed in is available to be assigned (contains 0)
#   Making sure the 'value' doesn't already appear in the row or column
#   Making sure the 'value' isn't in another position in the 3x3 grid for the position
def sudoku_cellPositionIsGood(thePuzzle,row,col,value):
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

