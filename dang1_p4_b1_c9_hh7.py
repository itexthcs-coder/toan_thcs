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

def bt_dang1_p4_b1_c9_hh7(self):
    cases = [
        (42, 112),
        (38, 118),
        (48, 108),
        (35, 130),
    ]
    ang_A, ext_B = random.choice(cases)
    ang_B = 180 - ext_B
    ang_C = 180 - ang_A - ang_B
    tri_type = 'tù' if max(ang_A, ang_B, ang_C) > 90 else 'nhọn'
    pairs = sorted([(ang_A, '\\widehat{A}', 'BC'), (ang_B, '\\widehat{B}', 'AC'), (ang_C, '\\widehat{C}', 'AB')], key=lambda t: t[0])
    a1, g1, s1 = pairs[0]
    a2, g2, s2 = pairs[1]
    a3, g3, s3 = pairs[2]

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (X) at (-1.5,0);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (1.5,2.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(X);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (X) circle (1pt) node[below left] {$x$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $\\widehat{A} = %s^{\\circ}$. Trên tia đối của tia $BC$ lấy điểm $x$ (vẽ tia $Bx$ là tia đối của tia $BC$) sao cho góc ngoài tại đỉnh $B$ là $\\widehat{ABx} = %s^{\\circ}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo các góc còn lại của $\\Delta ABC$ và cho biết $\\Delta ABC$ là tam giác nhọn, vuông hay tù.\n'
        '\\item Sắp xếp độ dài ba cạnh của $\\Delta ABC$ theo thứ tự từ bé đến lớn và giải thích vì sao.\n'
        '\\end{enumEX}'
        % (ang_A, ext_B, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\widehat{ABC}$ và $\\widehat{ABx}$ là hai góc kề bù nên:\\\\\n'
        '$\\widehat{ABC} = 180^{\\circ} - \\widehat{ABx} = 180^{\\circ} - %s^{\\circ} = %s^{\\circ}$.\\\\\n'
        'Áp dụng định lí tổng ba góc trong $\\Delta ABC$, ta có:\\\\\n'
        '$\\widehat{C} = 180^{\\circ} - (\\widehat{A} + \\widehat{ABC}) = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Vì góc lớn nhất của $\\Delta ABC$ có số đo là $%s^{\\circ}$ nên $\\Delta ABC$ là tam giác %s.\n'
        '\\item Trong $\\Delta ABC$, ta có $%s < %s < %s$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$).\\\\\n'
        'Áp dụng định lí quan hệ giữa góc và cạnh đối diện trong một tam giác (cạnh đối diện với góc lớn hơn là cạnh lớn hơn), ta suy ra thứ tự độ dài ba cạnh từ bé đến lớn là: $%s < %s < %s$.\n'
        '\\end{enumEX}'
        % (ext_B, ang_B, ang_A, ang_B, ang_C, max(ang_A, ang_B, ang_C), tri_type,
           g1, g2, g3, a1, a2, a3, s1, s2, s3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
