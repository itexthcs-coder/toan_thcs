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

def bt_dang4_p3_b2_c9_hh7(self):
    # Dạng 4: Vận dụng Bài 9.9 SGK tìm giá trị nguyên nhỏ nhất của x từ bất đẳng thức MN < BC
    mn_len, a_add, x_min = random.choice([
        (9, 1, 5),
        (11, 3, 5),
        (13, 1, 7),
        (10, 2, 5),
    ])
    rhs = Fraction(mn_len - a_add, 2)
    kq_str = str(x_min)

    def fmt_fr(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        return fmt_num(Decimal(str(fr.numerator / fr.denominator)))

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.6,0);\n'
        '\\coordinate (C) at (0,2.8);\n'
        '\\coordinate (M) at (1.8,0);\n'
        '\\coordinate (N) at (0,1.5);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
        '\\draw[line width=1pt, dashed] (N)--(B);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above left] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[left] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ vuông tại $A$. Lấy điểm $M$ nằm giữa $A$ và $B$, điểm $N$ nằm giữa $A$ và $C$. Biết $MN = %s\\text{ cm}$ và $BC = (2x + %s)\\text{ cm}$ với $x$ là số nguyên. Tìm giá trị nguyên nhỏ nhất của $x$. %s'
                     % (mn_len, a_add, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta AMN$ vuông tại $A$, góc $\\widehat{AMN}$ nhọn suy ra góc kề bù $\\widehat{NMB}$ tù, nên $MN < NB$.\\\\\n'
               'Tương tự, trong $\\Delta ABN$ vuông tại $A$, góc $\\widehat{ANB}$ nhọn suy ra góc kề bù $\\widehat{BNC}$ tù, nên $NB < BC$.\\\\\n'
               'Suy ra $MN < BC$, tức là $2x + %s > %s \\Leftrightarrow 2x > %s \\Leftrightarrow x > %s$.\\\\\n'
               'Vì $x \\in \\mathbb{Z}$ nên giá trị nhỏ nhất của $x$ là $%s$.'
               % (a_add, mn_len, mn_len - a_add, fmt_fr(rhs), x_min))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
