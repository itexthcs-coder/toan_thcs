# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang12_p4_b2_c3_ds6(self):
    # Classic 3x3 magic square shifted by center m:
    # center c_val = random.randint(-5, 3)
    # base Lo Shu centered at 0:
    # [ 3, -4,  1]
    # [-2,  0,  2]
    # [-1,  4, -3]
    # Multiply or add constant m: every row, col, diag sum = 3*m
    m = random.randint(-6, 4)
    grid = [
        [3 + m, -4 + m, 1 + m],
        [-2 + m, m, 2 + m],
        [-1 + m, 4 + m, -3 + m]
    ]
    row_sum = 3 * m
    # Hide 3 cells: A = (0,1), B = (1,0), C = (2,2) -> wait:
    # Keep row 0 col 0 (3+m), row 0 col 2 (1+m) -> A=(0,1) found from row 0!
    # Keep col 1: (0,1)=A, (1,1)=m, (2,1)=4+m -> also checks!
    # Keep col 0: (0,0), B=(1,0), (2,0) -> B found from col 0!
    # Keep diag (0,0)-(1,1)-(2,2): (0,0)=3+m, (1,1)=m, C=(2,2) -> C found from main diag!
    a_val = grid[0][1]
    b_val = grid[1][0]
    c_val = grid[2][2]
    expr_abc = a_val - b_val + c_val

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "$%s$ & $A$ & $%s$ \\\\\n"
        "\\hline\n"
        "$B$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$%s$ & $%s$ & $C$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (grid[0][0], grid[0][2], grid[1][1], grid[1][2], grid[2][0], grid[2][1])
    )

    noidungcauhoi = (
        "Cho bảng vuông $3 \\times 3$ dưới đây gồm các số nguyên, biết rằng tổng ba số trên mỗi hàng, mỗi cột và mỗi đường chéo đều bằng nhau:\n"
        + tbl +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tìm tổng không đổi của mỗi hàng trong bảng.\n"
        "\\item Tìm các số nguyên $A, B, C$ và tính giá trị của biểu thức $A - B + C$.\n"
        "\\end{enumEX}"
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Dựa vào đường chéo phụ (từ góc trên bên phải xuống góc dưới bên trái) đã biết đủ $3$ số, tổng không đổi của mỗi hàng là:\\\\"
        "$S = %s + %s + %s = %s$.\n"
        "\\item Tính từng ẩn theo tổng $S = %s$:\\\\"
        "- Từ hàng thứ nhất: $%s + A + %s = %s \\Rightarrow A = %s - (%s) = %s$.\\\\"
        "- Từ hàng thứ hai: $B + %s + %s = %s \\Rightarrow B = %s - (%s) = %s$.\\\\"
        "- Từ đường chéo chính: $%s + %s + C = %s \\Rightarrow C = %s - (%s) = %s$.\\\\"
        "Vậy $A = %s$, $B = %s$, $C = %s$.\\\\"
        "Khi đó $A - B + C = %s - %s + %s = %s$.\n"
        "\\end{enumEX}"
        % (fmt_p(grid[0][2]), fmt_p(grid[1][1]), fmt_p(grid[2][0]), row_sum,
           row_sum,
           fmt_p(grid[0][0]), fmt_p(grid[0][2]), row_sum, fmt_p(row_sum), grid[0][0] + grid[0][2], a_val,
           fmt_p(grid[1][1]), fmt_p(grid[1][2]), row_sum, fmt_p(row_sum), grid[1][1] + grid[1][2], b_val,
           fmt_p(grid[0][0]), fmt_p(grid[1][1]), row_sum, fmt_p(row_sum), grid[0][0] + grid[1][1], c_val,
           a_val, b_val, c_val,
           fmt_p(a_val), fmt_p(b_val), fmt_p(c_val), expr_abc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
