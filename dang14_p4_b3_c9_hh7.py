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

def bt_dang14_p4_b3_c9_hh7(self):
    ab, ac, bc = random.choice([(6, 9, 11), (5, 8, 10), (7, 10, 12)])
    low = bc
    high = ab + ac
    vals = list(range(low + 1, high))
    v_str = '; '.join(str(v) for v in vals)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.5,2.7);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (E) at (2.0,1.0);\n'
        '\\coordinate (K) at (3.18,1.19);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (E)--(C) (B)--(K);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (E) circle (1pt) node[above left] {$E$};\n'
        '\\fill (K) circle (1pt) node[above right] {$K$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và điểm $E$ nằm bên trong $\\Delta ABC$. Tia $BE$ cắt cạnh $AC$ tại $K$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $BC < EB + EC < AB + AC$.\n'
        '\\item Nếu tổng $EB + EC$ (tính theo $\\text{cm}$) là một số nguyên, hãy liệt kê các giá trị của $EB + EC$ và nêu giá trị nguyên nhỏ nhất, lớn nhất.\n'
        '\\end{enumEX}'
        % (ab, ac, bc, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta EBC$, ta có $EB + EC > BC$.\\\\\n'
        'Mặt khác, trong $\\Delta EKC$ có $EC < EK + KC \\Rightarrow EB + EC < EB + EK + KC = BK + KC$.\\\\\n'
        'Trong $\\Delta ABK$ có $BK < AB + AK \\Rightarrow BK + KC < AB + AK + KC = AB + AC$.\\\\\n'
        'Từ đó suy ra $BC < EB + EC < AB + AC$.\n'
        '\\item Thay số: $%s < EB + EC < %s + %s = %s$.\\\\\n'
        'Vì $EB + EC \\in \\mathbb{Z}$ nên $EB + EC \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\\\\\n'
        'Giá trị nguyên nhỏ nhất là $%s\\text{ cm}$, giá trị nguyên lớn nhất là $%s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (bc, ab, ac, high, v_str, vals[0], vals[-1])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
