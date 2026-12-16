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

def bt_dang9_p4_b1_c9_hh7(self):
    gamma = random.choice([36, 40, 44, 52])
    delta = random.choice([14, 18, 22, 26])
    ang_BDC = (180 - gamma) // 2
    ang_DBC = ang_BDC
    ang_B = ang_DBC + delta
    ang_A = ang_BDC - delta
    pairs = sorted([(ang_A, '\\widehat{A}', 'BC'), (ang_B, '\\widehat{ABC}', 'AC'), (gamma, '\\widehat{C}', 'AB')], key=lambda t: t[0])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.2,0);\n'
        '\\coordinate (C) at (2.2,3.8);\n'
        '\\coordinate (D) at (0.75,1.30);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có điểm $D$ nằm giữa $A$ và $C$ sao cho $BC = DC$. Biết $\\widehat{ACB} = %s^{\\circ}$ và $\\widehat{ABD} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Không dùng số đo góc, hãy giải thích vì sao luôn có $\\widehat{A} < \\widehat{ABC}$ (trong mọi trường hợp $BC = DC$ với $D$ nằm giữa $A$ và $C$).\n'
        '\\item Với số đo đã cho, hãy tính các góc $\\widehat{DBC}, \\widehat{ABC}, \\widehat{A}$ và sắp xếp độ dài ba cạnh của $\\Delta ABC$ theo thứ tự từ bé đến lớn.\n'
        '\\end{enumEX}'
        % (gamma, delta, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $D$ nằm giữa $A$ và $C$ nên tia $BD$ nằm giữa hai tia $BA$ và $BC$, suy ra $\\widehat{ABC} = \\widehat{ABD} + \\widehat{DBC} > \\widehat{DBC}$.\\\\\n'
        'Mặt khác, $\\Delta BCD$ cân tại $C$ (do $BC = DC$) nên $\\widehat{DBC} = \\widehat{BDC}$.\\\\\n'
        'Lại có $\\widehat{BDC}$ là góc ngoài tại đỉnh $D$ của $\\Delta ABD$, nên $\\widehat{BDC} = \\widehat{A} + \\widehat{ABD} > \\widehat{A}$.\\\\\n'
        'Từ đó suy ra $\\widehat{ABC} > \\widehat{DBC} = \\widehat{BDC} > \\widehat{A}$, vậy $\\widehat{A} < \\widehat{ABC}$.\n'
        '\\item Trong $\\Delta BCD$ cân tại $C$ có $\\widehat{C} = %s^{\\circ}$, nên $\\widehat{DBC} = \\widehat{BDC} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
        'Ta có $\\widehat{ABC} = \\widehat{DBC} + \\widehat{ABD} = %s^{\\circ} + %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Trong $\\Delta ABC$, $\\widehat{A} = 180^{\\circ} - (\\widehat{ABC} + \\widehat{C}) = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Vì $%s < %s < %s$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$), nên theo định lí quan hệ giữa góc và cạnh đối diện, thứ tự ba cạnh từ bé đến lớn là: $%s < %s < %s$.\n'
        '\\end{enumEX}'
        % (gamma, gamma, ang_BDC, ang_DBC, delta, ang_B, ang_B, gamma, ang_A,
           pairs[0][1], pairs[1][1], pairs[2][1],
           pairs[0][0], pairs[1][0], pairs[2][0],
           pairs[0][2], pairs[1][2], pairs[2][2])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
