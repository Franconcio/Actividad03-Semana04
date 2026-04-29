"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    count_x = 0
    count_o = 0
    for i, fila in enumerate(board):
        for j, valor in enumerate(fila):
            if board[i][j] == X:
                count_x = count_x + 1
            if board[i][j] == O:
                count_o = count_o + 1
    if count_x == count_o:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    casillas_vacias = set()
    for i, fila in enumerate(board):
        for j, valor in enumerate(fila):
            if valor == EMPTY:
                casillas_vacias.add((i, j))
    return casillas_vacias


def result(board, action):
    if action not in actions(board):
        raise Exception("Movimiento ilegal")
    i, j = action
    ficha = player(board)
    nuevo = copy.deepcopy(board)
    nuevo[i][j] = ficha
    return nuevo


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Verificar filas
    for fila in board:
        if fila[0] == fila[1] == fila[2] and fila[0] is not EMPTY:
            return fila[0]

    # Verificar columnas
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] is not EMPTY:
            return board[0][j]

    # Verificar diagonal principal (↘)
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not EMPTY:
        return board[0][0]

    # Verificar diagonal secundaria (↙)
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not EMPTY:
        return board[0][2]

    # No hay ganador
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # Si hay un ganador, el juego terminó
    if winner(board) is not None:
        return True

    # Si no quedan casillas vacías, el juego terminó (empate)
    if len(actions(board)) == 0:
        return True

    # El juego continúa
    return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    ganador = winner(board)
    if ganador == X:
        return 1
    elif ganador == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    turno = player(board)

    if turno == X:
        # X quiere maximizar
        mejor_valor = -math.inf
        mejor_accion = None
        for accion in actions(board):
            valor = min_value(result(board, accion))
            if valor > mejor_valor:
                mejor_valor = valor
                mejor_accion = accion
        return mejor_accion
    else:
        # O quiere minimizar
        mejor_valor = math.inf
        mejor_accion = None
        for accion in actions(board):
            valor = max_value(result(board, accion))
            if valor < mejor_valor:
                mejor_valor = valor
                mejor_accion = accion
        return mejor_accion


def max_value(board):
    """Retorna el valor máximo posible desde este estado (turno de X)."""
    if terminal(board):
        return utility(board)
    v = -math.inf
    for accion in actions(board):
        v = max(v, min_value(result(board, accion)))
    return v


def min_value(board):
    """Retorna el valor mínimo posible desde este estado (turno de O)."""
    if terminal(board):
        return utility(board)
    v = math.inf
    for accion in actions(board):
        v = min(v, max_value(result(board, accion)))
    return v
