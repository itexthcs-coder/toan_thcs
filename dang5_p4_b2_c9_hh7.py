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

def bt_dang5_p4_b2_c9_hh7(self):
    bc = random.choice([9, 12, 15])
    mn_max = bc - 1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.8,0);\n'
        '\\coordinate (C) at (0,3.0);\n'
        '\\coordinate (M) at (1.9,0);\n'
        '\\coordinate (N) at (0,1.6);\n'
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

    noidungcauhoi = (
        'Cho tam giác $ABC$ vuông tại $A$ có cạnh huyền $BC = %s\\text{ cm}$. Lấy điểm $M$ nằm giữa $A$ và $B$, điểm $N$ nằm giữa $A$ và $C$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $MN < NB < BC$.\n'
        '\\item Chứng minh chu vi tam giác $AMN$ nhỏ hơn chu vi tam giác $ABC$ và tìm giá trị nguyên lớn nhất có thể của đoạn thẳng $MN$ (theo $\\text{cm}$).\n'
        '\\end{enumEX}'
        % (bc, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét $\\Delta AMN$ vuông tại $A$, góc $\\widehat{AMN}$ là góc nhọn. Vì $M$ nằm giữa $A$ và $B$ nên $\\widehat{NMB}$ kề bù với $\\widehat{AMN}$, suy ra $\\widehat{NMB} > 90^{\\circ}$ (góc tù). Trong $\\Delta NMB$ tù tại $M$ nên $MN < NB$ $(1)$.\\\\\n'
        'Xét $\\Delta ABN$ vuông tại $A$, góc $\\widehat{ANB}$ là góc nhọn. Vì $N$ nằm giữa $A$ và $C$ nên $\\widehat{BNC}$ kề bù với $\\widehat{ANB}$, suy ra $\\widehat{BNC} > 90^{\\circ}$ (góc tù). Trong $\\Delta BNC$ tù tại $N$ nên $NB < BC$ $(2)$.\\\\\n'
        'Từ $(1)$ và $(2)$ suy ra $MN < NB < BC$.\n'
        '\\item Vì $M$ nằm giữa $A, B$ nên $AM < AB$; vì $N$ nằm giữa $A, C$ nên $AN < AC$; và theo câu a) ta có $MN < BC$.\\\\\n'
        'Cộng vế theo vế ba bất đẳng thức trên ta được $AM + AN + MN < AB + AC + BC$, tức là chu vi $\\Delta AMN$ nhỏ hơn chu vi $\\Delta ABC$.\\\\\n'
        'Mặt khác $MN < BC = %s\\text{ cm}$, nếu $MN$ là số nguyên thì giá trị lớn nhất có thể của $MN$ là $%s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (bc, mn_max)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
