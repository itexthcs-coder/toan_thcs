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

def bt_dang15_p4_b1_c9_hh7(self):
    ang_B, ang_C = random.choice([(72, 48), (68, 44), (80, 40), (64, 36)])
    ang_A = 180 - ang_B - ang_C
    ibc = ang_B // 2
    icb = ang_C // 2
    bic = 180 - ibc - icb

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (5.0,0);\n'
        '\\coordinate (A) at (1.6,3.0);\n'
        '\\coordinate (I) at (2.1,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(I)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (I) circle (1pt) node[above] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $\\widehat{B} = %s^{\\circ}$ và $\\widehat{C} = %s^{\\circ}$. Hai tia phân giác của $\\widehat{B}$ và $\\widehat{C}$ cắt nhau tại $I$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo ba góc của $\\Delta IBC$ và sắp xếp độ dài ba cạnh của $\\Delta IBC$ theo thứ tự từ bé đến lớn.\n'
        '\\item Chứng minh tổng quát rằng trong mọi tam giác $ABC$ có $\\widehat{B} > \\widehat{C}$ và $I$ là giao điểm hai tia phân giác của $\\widehat{B}, \\widehat{C}$, ta luôn có $IB < IC < BC$.\n'
        '\\end{enumEX}'
        % (ang_B, ang_C, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $BI$ và $CI$ lần lượt là tia phân giác của $\\widehat{B}$ và $\\widehat{C}$ nên:\\\\\n'
        '$\\widehat{IBC} = \\dfrac{\\widehat{B}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$; $\\widehat{ICB} = \\dfrac{\\widehat{C}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
        'Áp dụng định lí tổng ba góc trong $\\Delta IBC$, ta có:\\\\\n'
        '$\\widehat{BIC} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Vì $\\widehat{ICB} < \\widehat{IBC} < \\widehat{BIC}$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$), nên theo định lí quan hệ giữa góc và cạnh đối diện, ta có $IB < IC < BC$.\n'
        '\\item Trong trường hợp tổng quát với $\\widehat{B} > \\widehat{C}$, ta có $\\widehat{IBC} = \\dfrac{\\widehat{B}}{2} > \\dfrac{\\widehat{C}}{2} = \\widehat{ICB}$.\\\\\n'
        'Xét $\\Delta IBC$, do $\\widehat{IBC} > \\widehat{ICB}$ nên cạnh đối diện tương ứng thỏa mãn $IC > IB$ (hay $IB < IC$).\\\\\n'
        'Mặt khác, $\\widehat{BIC} = 180^{\\circ} - \\dfrac{\\widehat{B} + \\widehat{C}}{2} = 180^{\\circ} - \\dfrac{180^{\\circ} - \\widehat{A}}{2} = 90^{\\circ} + \\dfrac{\\widehat{A}}{2} > 90^{\\circ}$.\\\\\n'
        'Do $\\widehat{BIC}$ là góc tù nên trong $\\Delta IBC$, cạnh $BC$ đối diện với $\\widehat{BIC}$ là cạnh lớn nhất, suy ra $BC > IC$.\\\\\n'
        'Kết hợp lại, ta luôn có $IB < IC < BC$.\n'
        '\\end{enumEX}'
        % (ang_B, ibc, ang_C, icb, ibc, icb, bic, icb, ibc, bic)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
