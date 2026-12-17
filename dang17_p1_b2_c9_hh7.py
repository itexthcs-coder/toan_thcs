# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang17_p1_b2_c9_hh7(self):
    # Dạng 17: So sánh đoạn thẳng nối hai điểm trên hai cạnh góc vuông với cạnh huyền (Bài 9.9 SGK)
    A, B, C, M, N = random.choice([('A', 'B', 'C', 'M', 'N'), ('D', 'E', 'F', 'P', 'Q')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.6,0);\n'
        '\\coordinate (C) at (0,3.0);\n'
        '\\coordinate (M) at (1.8,0);\n'
        '\\coordinate (N) at (0,1.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
        '\\draw[line width=1pt, dashed] (N)--(B);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (N) circle (1pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (A, B, C, M, N)
    )

    noidungcauhoi = ('Cho $\\Delta %s%s%s$ vuông tại $%s$. Lấy điểm $%s$ nằm giữa $%s$ và $%s$, điểm $%s$ nằm giữa $%s$ và $%s$ (như hình vẽ). Dãy so sánh nào sau đây đúng? %s'
                     % (A, B, C, A, M, A, B, N, A, C, tikz))
    da = '$%s%s < %s%s < %s%s$' % (M, N, N, B, B, C)
    distractors = [
        '$%s%s < %s%s < %s%s$' % (N, B, M, N, B, C),
        '$%s%s < %s%s < %s%s$' % (M, N, B, C, N, B),
        '$%s%s < %s%s < %s%s$' % (B, C, N, B, M, N)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Trong $\\Delta %s%s%s$ vuông tại $%s$, $\\widehat{%s%s%s}$ nhọn nên góc kề bù $\\widehat{%s%s%s}$ tù, suy ra trong $\\Delta %s%s%s$ có $%s%s < %s%s$. Tương tự, trong $\\Delta %s%s%s$ vuông tại $%s$, $\\widehat{%s%s%s}$ nhọn nên $\\widehat{%s%s%s}$ tù, suy ra trong $\\Delta %s%s%s$ có $%s%s < %s%s$. Vậy $%s%s < %s%s < %s%s$.'
               % (A, M, N, A, A, M, N, N, M, B, N, M, B, M, N, N, B,
                  A, B, N, A, A, N, B, B, N, C, B, N, C, N, B, B, C,
                  M, N, N, B, B, C))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
