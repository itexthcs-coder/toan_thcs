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

def bt_dang13_p4_b3_c9_hh7(self):
    # (ab, bc, cd, da) so intersection allows exact 1 isosceles candidate!
    # Case 1: ab=3, bc=8, cd=4, da=7 -> 5<x<11 and 3<x<11 -> 5<x<11 -> {6, 7, 8, 9, 10}. Isosceles: x=7 (ADC) and x=8 (ABC)!
    # Let's state explicitly to find AC for ADC isosceles or list all isosceles solutions!
    ab, bc, cd, da = random.choice([
        (3, 8, 4, 7),   # 5<x<11: {6,7,8,9,10}; ABC cân tại C khi x=8, ADC cân tại A khi x=7
        (4, 9, 3, 8),   # 5<x<11: {6,7,8,9,10}; ABC cân tại C khi x=9, ADC cân tại A khi x=8
        (2, 7, 3, 8),   # 5<x<9: {6,7,8}; ABC cân tại C khi x=7, ADC cân tại A khi x=8
    ])
    l1, r1 = abs(bc - ab), ab + bc
    l2, r2 = abs(da - cd), cd + da
    l_int, r_int = max(l1, l2), min(r1, r2)
    vals = list(range(l_int + 1, r_int))
    v_str = '; '.join(str(v) for v in vals)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (B) at (1.5,2.2);\n'
        '\\coordinate (D) at (2.8,-2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tứ giác $ABCD$ gồm hai tam giác $\\Delta ABC$ và $\\Delta ADC$ có chung cạnh $AC$ (như hình vẽ), biết $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$, $CD = %s\\text{ cm}$ và $DA = %s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các giá trị nguyên (theo $\\text{cm}$) có thể có của đường chéo $AC$ để cả hai tam giác $\\Delta ABC$ và $\\Delta ADC$ đều tồn tại.\n'
        '\\item Với giá trị nguyên nào của $AC$ thì $\\Delta ABC$ là tam giác cân, và với giá trị nguyên nào của $AC$ thì $\\Delta ADC$ là tam giác cân?\n'
        '\\end{enumEX}'
        % (ab, bc, cd, da, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABC$: $%s - %s < AC < %s + %s \\Leftrightarrow %s < AC < %s$.\\\\\n'
        'Trong $\\Delta ADC$: $%s - %s < AC < %s + %s \\Leftrightarrow %s < AC < %s$.\\\\\n'
        'Kết hợp hai điều kiện suy ra $%s < AC < %s$. Vì $AC \\in \\mathbb{Z}$ nên $AC \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\n'
        '\\item Trong tập $\\{%s\\}$:\\\\\\\\\n'
        '- Để $\\Delta ABC$ cân thì $AC = AB = %s$ (không thuộc tập) hoặc $AC = BC = %s\\text{ cm}$ (thỏa mãn). Vậy $AC = %s\\text{ cm}$ thì $\\Delta ABC$ cân tại $C$.\\\\\n'
        '- Để $\\Delta ADC$ cân thì $AC = CD = %s$ (không thuộc tập) hoặc $AC = DA = %s\\text{ cm}$ (thỏa mãn). Vậy $AC = %s\\text{ cm}$ thì $\\Delta ADC$ cân tại $A$.\n'
        '\\end{enumEX}'
        % (bc, ab, bc, ab, l1, r1, da, cd, da, cd, l2, r2, l_int, r_int, v_str,
           v_str, ab, bc, bc, cd, da, da)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
