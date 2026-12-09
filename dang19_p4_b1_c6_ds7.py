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
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang19_p4_b1_c6_ds7(self):
    # Dạng 19: Ứng dụng trong Cơ khí & Truyền động (Bánh răng ăn khớp)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pairs = [(48, 32), (60, 40), (54, 36), (45, 30), (72, 48), (64, 48)]
        rA, rB = random.choice(pairs)
        vA = random.choice([80, 100, 120, 140, 160])
        vB = (rA * vA) // rB

        noidungcauhoi = ('''Trong một hộp số cơ khí, bánh răng chủ động $A$ có $%s$ răng ăn khớp trực tiếp với bánh răng bị động $B$ có $%s$ răng. Biết rằng trong cùng một khoảng thời gian, số vòng quay và số răng của hai bánh răng ăn khớp có tích không đổi. Nếu bánh răng $A$ quay được $%s$ vòng thì bánh răng $B$ quay được bao nhiêu vòng?'''
                         % (rA, rB, vA))

        loigiai = ('''Gọi số vòng quay của bánh răng bị động $B$ trong cùng khoảng thời gian đó là $x$ (vòng, $x > 0$).\\*
Vì tích của số răng và số vòng quay của hai bánh răng ăn khớp là không đổi nên ta có đẳng thức tích:\\*
$%s \\cdot x = %s \\cdot %s$\\*
Từ đẳng thức tích này, ta lập được tỉ lệ thức:\\*
$$\\frac{x}{%s} = \\frac{%s}{%s}$$\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta suy ra:\\*
$x = \\frac{%s \\cdot %s}{%s} = %s$ (vòng, thỏa mãn điều kiện $x > 0$).\\*
Bảng đối chiếu thông số truyền động của hai bánh răng:\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{Bánh răng} & \\textbf{Số răng} & \\textbf{Số vòng quay} & \\textbf{Tích (Số răng $\\times$ Số vòng)} \\\\
\\hline
Bánh răng $A$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Bánh răng $B$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Vậy bánh răng $B$ quay được $%s$ vòng.'''
                   % (rB, rA, vA,
                      vA, rA, rB,
                      vA, rA, rB, vB,
                      rA, vA, rA * vA,
                      rB, vB, rB * vB,
                      vB))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
