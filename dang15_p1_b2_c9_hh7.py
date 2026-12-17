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

def bt_dang15_p1_b2_c9_hh7(self):
    # Dạng 15: Quan hệ đường vuông góc và đường xiên trên hình vuông ABCD
    a = random.choice([2, 3, 4, 5])
    mode = random.choice(['compare_AM', 'equidistant_lines'])
    if mode == 'compare_AM':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.5);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (2.5,0);\n'
            '\\coordinate (D) at (2.5,2.5);\n'
            '\\coordinate (M) at (1.4,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M) (A)--(C);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = ('Cho hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$, lấy điểm $M$ nằm giữa $B$ và $C$. Sắp xếp ba đoạn thẳng $AB, AM, AC$ theo thứ tự độ dài tăng dần: %s' % (a, tikz))
        da = '$AB < AM < AC$'
        distractors = ['$AM < AB < AC$', '$AB < AC < AM$', '$AC < AM < AB$']
        loigiai = ('Trong hình vuông $ABCD$, $AB \\perp BC$ tại $B$, nên từ $A$ đến đường thẳng $BC$ thì $AB$ là đường vuông góc còn $AM, AC$ là đường xiên, suy ra $AB < AM$. Mặt khác $M$ nằm giữa $B$ và $C$ nên $BM < BC$, trong $\\Delta AMC$ có $\\widehat{AMB}$ nhọn $\\Rightarrow \\widehat{AMC}$ tù $\\Rightarrow AM < AC$. Vậy $AB < AM < AC$.')
    else:
        noidungcauhoi = ('Cho hình vuông $ABCD$ cạnh bằng $%s\\text{ cm}$. Ngoài đỉnh $A$ (có khoảng cách đến hai đường thẳng $AB, AD$ đều bằng $0$), đỉnh nào trong các đỉnh còn lại của hình vuông cách đều hai đường thẳng $AB$ và $AD$?' % a)
        da = 'Đỉnh $C$'
        distractors = ['Đỉnh $B$', 'Đỉnh $D$', 'Cả đỉnh $B$ và đỉnh $D$']
        loigiai = ('Khoảng cách từ đỉnh $C$ đến đường thẳng $AB$ là $CB = %s\\text{ cm}$ và đến đường thẳng $AD$ là $CD = %s\\text{ cm}$. Vì $CB = CD = %s\\text{ cm}$ nên đỉnh $C$ cách đều hai đường thẳng $AB$ và $AD$ (trong khi $B \\in AB$ và $D \\in AD$).' % (a, a, a))

    list_1 = ['\\True ' + da] + distractors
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
