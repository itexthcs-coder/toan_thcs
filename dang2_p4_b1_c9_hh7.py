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

def bt_dang2_p4_b1_c9_hh7(self):
    ratios = random.choice([(3, 4, 5), (4, 5, 6), (2, 3, 4), (3, 5, 7)])
    r1, r2, r3 = ratios
    k = random.choice([Decimal('1.2'), Decimal('1.5'), Decimal('2'), Decimal('2.5')])
    ab = Decimal(r1) * k
    bc = Decimal(r2) * k
    ca = Decimal(r3) * k
    P = ab + bc + ca
    rsum = r1 + r2 + r3

    noidungcauhoi = (
        'Cho tam giác $ABC$ có chu vi bằng $%s\\text{ cm}$ và độ dài ba cạnh $AB, BC, CA$ lần lượt tỉ lệ với $%s; %s; %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài mỗi cạnh của tam giác $ABC$.\n'
        '\\item Sắp xếp ba góc trong của tam giác $ABC$ theo thứ tự từ bé đến lớn. Từ đó so sánh số đo các góc ngoài tại ba đỉnh $A, B, C$ của tam giác $ABC$.\n'
        '\\end{enumEX}'
        % (fmt_num(P), r1, r2, r3)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo giả thiết, ta có $\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s}$ và $AB + BC + CA = %s$.\\\\\n'
        'Áp dụng tính chất dãy tỉ số bằng nhau, ta được:\\\\\n'
        '$\\dfrac{AB}{%s} = \\dfrac{BC}{%s} = \\dfrac{CA}{%s} = \\dfrac{AB + BC + CA}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$.\\\\\n'
        'Suy ra $AB = %s \\cdot %s = %s\\text{ cm}$; $BC = %s \\cdot %s = %s\\text{ cm}$; $CA = %s \\cdot %s = %s\\text{ cm}$.\n'
        '\\item Vì $%s < %s < %s$ nên $AB < BC < CA$.\\\\\n'
        'Trong $\\Delta ABC$, đối diện với các cạnh $AB, BC, CA$ lần lượt là các góc $\\widehat{C}, \\widehat{A}, \\widehat{B}$.\\\\\n'
        'Theo định lí quan hệ giữa góc và cạnh đối diện, ta có: $\\widehat{C} < \\widehat{A} < \\widehat{B}$.\\\\\n'
        'Gọi các góc ngoài tại ba đỉnh $A, B, C$ lần lượt là $\\widehat{A}_{\\text{ngoài}} = 180^{\\circ} - \\widehat{A}$, $\\widehat{B}_{\\text{ngoài}} = 180^{\\circ} - \\widehat{B}$ và $\\widehat{C}_{\\text{ngoài}} = 180^{\\circ} - \\widehat{C}$.\\\\\n'
        'Vì $\\widehat{C} < \\widehat{A} < \\widehat{B}$ nên $180^{\\circ} - \\widehat{C} > 180^{\\circ} - \\widehat{A} > 180^{\\circ} - \\widehat{B}$, tức là $\\widehat{C}_{\\text{ngoài}} > \\widehat{A}_{\\text{ngoài}} > \\widehat{B}_{\\text{ngoài}}$.\n'
        '\\end{enumEX}'
        % (r1, r2, r3, fmt_num(P),
           r1, r2, r3, r1, r2, r3, fmt_num(P), rsum, fmt_num(k),
           r1, fmt_num(k), fmt_num(ab), r2, fmt_num(k), fmt_num(bc), r3, fmt_num(k), fmt_num(ca),
           fmt_num(ab), fmt_num(bc), fmt_num(ca))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
