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

def bt_dang19_p1_b2_c9_hh7(self):
    # Dạng 19: So sánh hai đường xiên ở hai phía của chân đường vuông góc H
    hm, hn = random.choice([(3, 5), (4, 7), (Decimal('2.5'), Decimal('4.2'))])
    am_val = random.choice([5, 6, 7])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.4,0);\n'
        '\\coordinate (R) at (3.6,0);\n'
        '\\coordinate (M) at (-1.5,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (K) at (1.5,0);\n'
        '\\coordinate (N) at (2.9,0);\n'
        '\\coordinate (A) at (0,2.5);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(M) (A)--(H) (A)--(N);\n'
        '\\draw[line width=1pt, dashed] (A)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Từ điểm $A$ ngoài đường thẳng $d$, kẻ đường vuông góc $AH$ ($H \\in d$). Lấy hai điểm $M, N$ trên $d$ nằm ở hai phía khác nhau đối với $H$ sao cho $HM = %s\\text{ cm}$ và $HN = %s\\text{ cm}$. Lấy điểm $K$ trên tia $HN$ sao cho $HK = HM$. Biết $AM = %s\\text{ cm}$, khẳng định nào sau đây đúng? %s'
                     % (fmt_num(hm), fmt_num(hn), am_val, tikz))
    da = '$AN > %s\\text{ cm}$' % am_val
    distractors = [
        '$AN < %s\\text{ cm}$' % am_val,
        '$AN = %s\\text{ cm}$' % am_val,
        '$AN \\le %s\\text{ cm}$' % am_val
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Xét hai tam giác vuông $AHM$ và $AHK$ (vuông tại $H$) có $AH$ chung và $HM = HK$, suy ra $\\Delta AHM = \\Delta AHK$ (hai cạnh góc vuông), do đó $AK = AM = %s\\text{ cm}$. Vì $HK = %s\\text{ cm} < %s\\text{ cm} = HN$ và $K, N$ nằm cùng phía đối với $H$ nên $K$ nằm giữa $H$ và $N$, suy ra $\\widehat{AKN}$ tù và $AN > AK = %s\\text{ cm}$.'
               % (am_val, fmt_num(hm), fmt_num(hn), am_val))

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
