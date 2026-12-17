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

def bt_dang15_p3_b3_c9_hh7(self):
    ab, ac, bc = random.choice([(6, 9, 11), (5, 8, 10), (7, 10, 13), (4, 7, 8)])
    low = bc
    high = ab + ac
    vals = list(range(low + 1, high))
    ans = sum(vals)
    kq_str = str(ans)
    v_str = '; '.join(str(v) for v in vals)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.7,2.6);\n'
        '\\coordinate (E) at (2.0,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (E)--(B) (E)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (E) circle (1pt) node[above] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Lấy điểm $E$ nằm bên trong $\\Delta ABC$. Biết tổng $EB + EC$ (tính theo $\\text{cm}$) là một số nguyên, hãy tính tổng tất cả các giá trị nguyên mà $EB + EC$ có thể nhận được. %s'
                     % (ab, ac, bc, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Trong $\\Delta EBC$, theo bất đẳng thức tam giác ta có $EB + EC > BC = %s\\text{ cm}$.\\\\\n'
               'Theo kết quả Bài 9.12 SGK, vì $E$ nằm bên trong $\\Delta ABC$ nên $EB + EC < AB + AC = %s + %s = %s\\text{ cm}$.\\\\\n'
               'Từ $%s < EB + EC < %s$ với $EB + EC \\in \\mathbb{Z}$, các giá trị có thể có là $\\{%s\\}$.\\\\\n'
               'Tổng các giá trị đó bằng $%s$.'
               % (bc, ab, ac, high, low, high, v_str, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
