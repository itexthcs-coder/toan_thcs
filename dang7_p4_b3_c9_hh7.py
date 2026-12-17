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

def bt_dang7_p4_b3_c9_hh7(self):
    ab, ac = random.choice([(6, 10), (5, 9), (7, 11)])
    half_diff = Fraction(ac - ab, 2)
    half_sum = Fraction(ab + ac, 2)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.8);\n'
        '\\coordinate (B) at (-1.8,0);\n'
        '\\coordinate (C) at (3.4,0);\n'
        '\\coordinate (M) at (0.8,0);\n'
        '\\coordinate (D) at (1.6,-2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (M) circle (1pt) node[above left] {$M$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và $M$ là trung điểm của $BC$. Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MD = MA$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $\\Delta ABM = \\Delta DCM$ và chứng minh $\\dfrac{AC - AB}{2} < AM < \\dfrac{AB + AC}{2}$, từ đó tìm các giá trị nguyên của $AM$ (theo $\\text{cm}$).\n'
        '\\item Gọi $BN$ và $CP$ là hai đường trung tuyến còn lại của $\\Delta ABC$. Chứng minh $AM + BN + CP < AB + BC + CA$.\n'
        '\\end{enumEX}'
        % (ab, ac, tikz)
    )

    vals = list(range(int(float(half_diff)) + 1, int(float(half_sum))))
    v_str = '; '.join(str(v) for v in vals)

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét $\\Delta ABM$ và $\\Delta DCM$ có $MB = MC$, $\\widehat{AMB} = \\widehat{DMC}$ (hai góc đối đỉnh) và $MA = MD$, suy ra $\\Delta ABM = \\Delta DCM$ (c.g.c), nên $CD = AB$.\\\\\n'
        'Trong $\\Delta ACD$, theo bất đẳng thức tam giác ta có $AC - CD < AD < AC + CD$.\\\\\n'
        'Thay $CD = AB$ và $AD = 2AM$, ta được $AC - AB < 2AM < AB + AC \\Rightarrow \\dfrac{AC - AB}{2} < AM < \\dfrac{AB + AC}{2}$.\\\\\n'
        'Thay $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$: $%s < AM < %s$. Vì $AM \\in \\mathbb{Z}$ nên $AM \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\n'
        '\\item Tương tự câu a), ta có:\\\\\\\\\n'
        '$AM < \\dfrac{AB + AC}{2}$, $BN < \\dfrac{BA + BC}{2}$, $CP < \\dfrac{CA + CB}{2}$.\\\\\n'
        'Cộng vế theo vế ba bất đẳng thức trên suy ra $AM + BN + CP < AB + BC + CA$.\n'
        '\\end{enumEX}'
        % (ab, ac, fmt_num(half_diff), fmt_num(half_sum), v_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
