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

def bt_dang1_p1_b2_c9_hh7(self):
    # Dạng 1: Nhận biết đường vuông góc, chân đường vuông góc và đường xiên từ hình vẽ
    pts = random.choice([('A', 'H', 'M', 'd'), ('P', 'K', 'Q', 'a'), ('B', 'I', 'N', 'm')])
    A, H, M, d = pts
    ask = random.choice(['perp', 'slant', 'foot'])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-1,0);\n'
        '\\coordinate (R) at (4.5,0);\n'
        '\\coordinate (H) at (1,0);\n'
        '\\coordinate (M) at (3.2,0);\n'
        '\\coordinate (A) at (1,2.6);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (1.25,0)--(1.25,0.25)--(1,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (H) circle (1pt) node[below] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below] {$%s$};\n'
        '\\node[above right] at (R) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (A, H, M, d)
    )

    if ask == 'perp':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây, từ điểm $%s$ nằm ngoài đường thẳng $%s$, kẻ $%s%s \\perp %s$ tại $%s$ và lấy điểm $%s \\in %s$ ($%s \\neq %s$). Đoạn thẳng nào là đường vuông góc kẻ từ $%s$ đến đường thẳng $%s$? %s'
                         % (A, d, A, H, d, H, M, d, M, H, A, d, tikz))
        da = 'Đoạn thẳng $%s%s$' % (A, H)
        distractors = ['Đoạn thẳng $%s%s$' % (A, M), 'Đoạn thẳng $%s%s$' % (H, M), 'Đường thẳng $%s$' % d]
        loigiai = ('Vì $%s%s \\perp %s$ tại $%s$ nên đoạn thẳng $%s%s$ gọi là đoạn vuông góc (hay đường vuông góc) kẻ từ điểm $%s$ đến đường thẳng $%s$.'
                   % (A, H, d, H, A, H, A, d))
    elif ask == 'slant':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết $%s%s \\perp %s$ tại $%s$ và $%s$ là điểm nằm trên $%s$ ($%s \\neq %s$). Đoạn thẳng nào là đường xiên kẻ từ $%s$ đến đường thẳng $%s$? %s'
                         % (A, H, d, H, M, d, M, H, A, d, tikz))
        da = 'Đoạn thẳng $%s%s$' % (A, M)
        distractors = ['Đoạn thẳng $%s%s$' % (A, H), 'Đoạn thẳng $%s%s$' % (H, M), 'Đường thẳng $%s$' % d]
        loigiai = ('Vì $%s \\in %s$ và $%s \\neq %s$ (với $%s$ là chân đường vuông góc hạ từ $%s$ xuống $%s$) nên đoạn thẳng $%s%s$ là một đường xiên kẻ từ $%s$ đến đường thẳng $%s$.'
                   % (M, d, M, H, H, A, d, A, M, A, d))
    else:
        noidungcauhoi = ('Quan sát hình vẽ dưới đây, biết $%s%s \\perp %s$ tại $%s$ và $%s \\in %s$ ($%s \\neq %s$). Điểm nào được gọi là chân đường vuông góc hạ từ $%s$ xuống đường thẳng $%s$? %s'
                         % (A, H, d, H, M, d, M, H, A, d, tikz))
        da = 'Điểm $%s$' % H
        distractors = ['Điểm $%s$' % A, 'Điểm $%s$' % M, 'Mọi điểm thuộc đường thẳng $%s$' % d]
        loigiai = ('Từ điểm $%s$ ngoài đường thẳng $%s$, kẻ đường thẳng vuông góc với $%s$ tại $%s$, khi đó $%s$ được gọi là chân đường vuông góc hạ từ $%s$ xuống đường thẳng $%s$.'
                   % (A, d, d, H, H, A, d))

    da_d = '\\True ' + da
    list_1 = [da_d] + distractors
    random.shuffle(list_1)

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
