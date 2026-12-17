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

def bt_dang9_p3_b2_c9_hh7(self):
    # Dạng 9: Hai đường thẳng song song, đoạn vuông góc AB, đường xiên AC và phân giác góc CAB -> tính góc ADB
    gamma = random.choice([32, 38, 44, 52])
    cab = 90 - gamma
    dab = cab // 2
    adb = 90 - dab
    kq_str = str(adb)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L1) at (-0.6,2.3);\n'
        '\\coordinate (R1) at (4.5,2.3);\n'
        '\\coordinate (L2) at (-0.6,0);\n'
        '\\coordinate (R2) at (4.5,0);\n'
        '\\coordinate (A) at (0.8,2.3);\n'
        '\\coordinate (B) at (0.8,0);\n'
        '\\coordinate (D) at (1.9,0);\n'
        '\\coordinate (C) at (3.9,0);\n'
        '\\draw[line width=1pt] (L1)--(R1) (L2)--(R2) (A)--(B) (A)--(D) (A)--(C);\n'
        '\\draw[line width=1pt] (1.05,0)--(1.05,0.25)--(0.8,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\node[left] at (L1) {$a$};\n'
        '\\node[left] at (L2) {$b$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho hai đường thẳng song song $a // b$. Từ điểm $A \\in a$, hạ đoạn vuông góc $AB$ xuống $b$ ($B \\in b$) và kẻ đường xiên $AC$ ($C \\in b, C \\neq B$) sao cho $\\widehat{ACB} = %s^{\\circ}$. Tia phân giác của góc $\\widehat{CAB}$ cắt $BC$ tại $D$. Tính số đo góc $\\widehat{ADB}$ (theo đơn vị độ). %s'
                     % (gamma, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta ABC$ vuông tại $B$, ta có $\\widehat{CAB} = 90^{\\circ} - \\widehat{ACB} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
               'Vì $AD$ là tia phân giác của $\\widehat{CAB}$ nên $\\widehat{DAB} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
               'Trong $\\Delta ABD$ vuông tại $B$, ta có $\\widehat{ADB} = 90^{\\circ} - \\widehat{DAB} = 90^{\\circ} - %s^{\\circ} = %s^{\\circ}$.'
               % (gamma, cab, cab, dab, dab, adb))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
