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

def bt_dang6_p4_b1_c9_hh7(self):
    ab, ac = random.choice([(4, 7), (5, 9), (6, 10), (7, 12)])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.5,3);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.2,0);\n'
        '\\coordinate (D) at (2.05,0);\n'
        '\\coordinate (E) at (3.32,1.53);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (D)--(E);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Tia phân giác của góc $A$ cắt cạnh $BC$ tại $D$. Trên cạnh $AC$ lấy điểm $E$ sao cho $AE = AB$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $\\Delta ABD = \\Delta AED$, từ đó suy ra $BD = DE$ và $\\widehat{AED} = \\widehat{B}$.\n'
        '\\item Chứng minh $\\widehat{DEC} > \\widehat{C}$ và từ đó suy ra $BD < DC$.\n'
        '\\end{enumEX}'
        % (ab, ac, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét $\\Delta ABD$ và $\\Delta AED$, ta có:\\\\\n'
        '$AB = AE$ (theo giả thiết);\\\\\n'
        '$\\widehat{BAD} = \\widehat{EAD}$ (vì $AD$ là tia phân giác của $\\widehat{BAC}$);\\\\\n'
        '$AD$ là cạnh chung.\\\\\n'
        'Vậy $\\Delta ABD = \\Delta AED$ (c.g.c).\\\\\n'
        'Suy ra $BD = DE$ (hai cạnh tương ứng) và $\\widehat{B} = \\widehat{AED}$ (hai góc tương ứng).\n'
        '\\item Ta có $\\widehat{AED} + \\widehat{DEC} = 180^{\\circ}$ (hai góc kề bù), mà $\\widehat{AED} = \\widehat{B}$ nên $\\widehat{DEC} = 180^{\\circ} - \\widehat{B}$.\\\\\n'
        'Mặt khác trong $\\Delta ABC$, tổng ba góc là $\\widehat{A} + \\widehat{B} + \\widehat{C} = 180^{\\circ} \\Rightarrow 180^{\\circ} - \\widehat{B} = \\widehat{A} + \\widehat{C}$.\\\\\n'
        'Suy ra $\\widehat{DEC} = \\widehat{A} + \\widehat{C}$. Vì $\\widehat{A} > 0^{\\circ}$ nên $\\widehat{DEC} > \\widehat{C}$.\\\\\n'
        'Xét $\\Delta DEC$ có $\\widehat{DEC} > \\widehat{C}$, theo định lí quan hệ giữa góc và cạnh đối diện ta được $DC > DE$.\\\\\n'
        'Mà $DE = BD$ (chứng minh trên) nên $DC > BD$, hay $BD < DC$.\n'
        '\\end{enumEX}'
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
