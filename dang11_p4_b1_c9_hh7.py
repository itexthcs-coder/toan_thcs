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

def bt_dang11_p4_b1_c9_hh7(self):
    # (p, q, r, ang_A, ang_B, ang_C, lcm_val)
    configs = [
        (2, 3, 6, 90, 60, 30, 6),
        (3, 4, 6, 80, 60, 40, 12),
        (1, 2, 6, 108, 54, 18, 6),
        (3, 5, 15, 100, 60, 20, 15),
        (3, 6, 10, 100, 50, 30, 30),
    ]
    p, q, r, a, b, c, L = random.choice(configs)
    ka, kb, kc = L // p, L // q, L // r
    k_sum = ka + kb + kc
    part_val = 180 // k_sum
    bad = a // 2
    adb = 180 - b - bad
    pairs_abc = sorted([(a, '\\widehat{A}', 'BC'), (b, '\\widehat{B}', 'AC'), (c, '\\widehat{C}', 'AB')], key=lambda t: t[0])
    pairs_abd = sorted([(bad, '\\widehat{BAD}', 'BD'), (b, '\\widehat{B}', 'AD'), (adb, '\\widehat{ADB}', 'AB')], key=lambda t: t[0])

    noidungcauhoi = (
        'Cho tam giác $ABC$ có các góc thỏa mãn $%s\\widehat{A} = %s\\widehat{B} = %s\\widehat{C}$. Gọi $AD$ là tia phân giác của $\\widehat{A}$ ($D \\in BC$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo các góc của $\\Delta ABC$ và sắp xếp độ dài ba cạnh của $\\Delta ABC$ theo thứ tự từ bé đến lớn.\n'
        '\\item Tính số đo các góc của $\\Delta ABD$, từ đó sắp xếp độ dài ba cạnh của $\\Delta ABD$ theo thứ tự từ bé đến lớn.\n'
        '\\end{enumEX}'
        % ('' if p == 1 else str(p), q, r)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chia cả ba vế của đẳng thức $%s\\widehat{A} = %s\\widehat{B} = %s\\widehat{C}$ cho $%s$, ta được:\\\\\n'
        '$\\dfrac{\\widehat{A}}{%s} = \\dfrac{\\widehat{B}}{%s} = \\dfrac{\\widehat{C}}{%s}$.\\\\\n'
        'Áp dụng tính chất dãy tỉ số bằng nhau và $\\widehat{A} + \\widehat{B} + \\widehat{C} = 180^{\\circ}$:\\\\\n'
        '$\\dfrac{\\widehat{A}}{%s} = \\dfrac{\\widehat{B}}{%s} = \\dfrac{\\widehat{C}}{%s} = \\dfrac{\\widehat{A} + \\widehat{B} + \\widehat{C}}{%s + %s + %s} = \\dfrac{180^{\\circ}}{%s} = %s^{\\circ}$.\\\\\n'
        'Suy ra $\\widehat{A} = %s^{\\circ}$, $\\widehat{B} = %s^{\\circ}$, $\\widehat{C} = %s^{\\circ}$.\\\\\n'
        'Vì $%s < %s < %s$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$) nên thứ tự độ dài ba cạnh là: $%s < %s < %s$.\n'
        '\\item Vì $AD$ là tia phân giác của $\\widehat{A}$ nên $\\widehat{BAD} = \\dfrac{\\widehat{A}}{2} = \\dfrac{%s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
        'Trong $\\Delta ABD$, ta có $\\widehat{B} = %s^{\\circ}$ và $\\widehat{BAD} = %s^{\\circ}$, suy ra:\\\\\n'
        '$\\widehat{ADB} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Vì $%s < %s < %s$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$), nên theo định lí quan hệ giữa góc và cạnh đối diện, trong $\\Delta ABD$ ta có: $%s < %s < %s$.\n'
        '\\end{enumEX}'
        % ('' if p == 1 else str(p), q, r, L,
           ka, kb, kc,
           ka, kb, kc, ka, kb, kc, k_sum, part_val,
           a, b, c,
           pairs_abc[0][1], pairs_abc[1][1], pairs_abc[2][1],
           pairs_abc[0][0], pairs_abc[1][0], pairs_abc[2][0],
           pairs_abc[0][2], pairs_abc[1][2], pairs_abc[2][2],
           a, bad, b, bad, b, bad, adb,
           pairs_abd[0][1], pairs_abd[1][1], pairs_abd[2][1],
           pairs_abd[0][0], pairs_abd[1][0], pairs_abd[2][0],
           pairs_abd[0][2], pairs_abd[1][2], pairs_abd[2][2])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
