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

def bt_dang13_p1_b2_c9_hh7(self):
    # Dạng 13: So sánh hai đường xiên dựa vào khoảng cách từ chân đường vuông góc trên cùng một tia (H.9.11)
    hm, hn = random.choice([(2, 5), (3, 7), (4, 9), (Decimal('2.5'), Decimal('4.8'))])
    A, H, M, N, d = random.choice([('A', 'H', 'M', 'N', 'd'), ('B', 'K', 'E', 'F', 'a')])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.8,0);\n'
        '\\coordinate (R) at (4.6,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (M) at (1.8,0);\n'
        '\\coordinate (N) at (3.8,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(H) (A)--(M) (A)--(N);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (H) circle (1pt) node[below] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\fill (N) circle (1pt) node[below] {$%s$};\n'
        '\\node[above right] at (R) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (A, H, M, N, d)
    )

    noidungcauhoi = ('Cho điểm $%s$ nằm ngoài đường thẳng $%s$, kẻ đường vuông góc $%s%s$ ($%s \\in %s$). Trên một tia gốc $%s$ nằm trên đường thẳng $%s$, lấy hai điểm $%s, %s$ sao cho $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$. Sắp xếp các đoạn thẳng $%s%s, %s%s, %s%s$ theo thứ tự độ dài tăng dần: %s'
                     % (A, d, A, H, H, d, H, d, M, N, H, M, fmt_num(hm), H, N, fmt_num(hn), A, H, A, M, A, N, tikz))

    da = '$%s%s < %s%s < %s%s$' % (A, H, A, M, A, N)
    distractors = [
        '$%s%s < %s%s < %s%s$' % (A, H, A, N, A, M),
        '$%s%s < %s%s < %s%s$' % (A, M, A, H, A, N),
        '$%s%s < %s%s < %s%s$' % (A, N, A, M, A, H)
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Vì $%s%s$ là đường vuông góc và $%s%s$ là đường xiên nên $%s%s < %s%s$. Mặt khác, vì $%s%s < %s%s$ ($%s < %s$) nên $%s$ nằm giữa $%s$ và $%s$. Trong $\\Delta %s%s%s$ vuông tại $%s$, góc $\\widehat{%s%s%s}$ nhọn nên góc kề bù $\\widehat{%s%s%s}$ là góc tù. Trong $\\Delta %s%s%s$ tù tại $%s$, cạnh đối diện $%s%s$ lớn hơn $%s%s$. Vậy $%s%s < %s%s < %s%s$.'
               % (A, H, A, M, A, H, A, M, H, M, H, N, fmt_num(hm), fmt_num(hn), M, H, N,
                  A, H, M, H, A, M, H, A, M, N, A, M, N, M, A, N, A, M, A, H, A, M, A, N))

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
