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

def bt_dang8_p4_b1_c9_hh7(self):
    # A = 3x - 10, B = x + 25 -> C = 165 - 4x
    # Variants with clean integer bounds
    configs = [
        # (k1, c1, k2, c2, s1_label, s2_label, x_min, x_max)
        # Case 1: A = 3x - 10, B = x + 25 => C = 165 - 4x. BC largest <=> A > B (x > 17.5), A > C (7x > 175 => x > 25), C > 0 (4x < 165 => x < 41.25) -> 26 <= x <= 41
        (3, -10, 1, 25, '3x - 10', 'x + 25', 26, 41),
        # Case 2: A = 3x - 14, B = x + 20 => C = 174 - 4x. A > B (2x > 34 => x > 17), A > C (7x > 188 => x > 26.85), C > 0 (x < 43.5) -> 27 <= x <= 43
        (3, -14, 1, 20, '3x - 14', 'x + 20', 27, 43),
        # Case 3: A = 2x + 12, B = x + 28 => C = 140 - 3x. A > B (x > 16), A > C (5x > 128 => x > 25.6), C > 0 (x < 46.6) -> 26 <= x <= 46
        (2, 12, 1, 28, '2x + 12', 'x + 28', 26, 46),
        # Case 4: A = 2x + 16, B = x + 30 => C = 134 - 3x. A > B (x > 14), A > C (5x > 118 => x > 23.6), C > 0 (x < 44.6) -> 24 <= x <= 44
        (2, 16, 1, 30, '2x + 16', 'x + 30', 24, 44),
    ]
    k1, c1, k2, c2, s1, s2, x_min, x_max = random.choice(configs)
    kc = -(k1 + k2)
    cc = 180 - (c1 + c2)
    sc = '%s - %sx' % (cc, abs(kc))

    # Conditions: (k1 - k2)x > c2 - c1  and  (k1 - kc)x > cc - c1  and  abs(kc)*x < cc
    dk_ab_rhs = Fraction(c2 - c1, k1 - k2)
    dk_ac_rhs = Fraction(cc - c1, k1 - kc)
    dk_c_rhs = Fraction(cc, abs(kc))

    def fmt_frac_dec(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        val = float(fr)
        return fmt_num(Decimal(str(round(val, 2))) if fr.denominator in (2, 4, 5, 10) else fr)

    a_val = k1 * x_min + c1
    b_val = k2 * x_min + c2
    c_val = cc + kc * x_min
    pairs = sorted([(a_val, '\\widehat{A}', 'BC'), (b_val, '\\widehat{B}', 'AC'), (c_val, '\\widehat{C}', 'AB')], key=lambda t: t[0])

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $\\widehat{A} = (%s)^{\\circ}$ và $\\widehat{B} = (%s)^{\\circ}$ với $x$ là một số nguyên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Biểu diễn số đo góc $\\widehat{C}$ theo $x$ và tìm tất cả các giá trị nguyên của $x$ để cạnh $BC$ là cạnh lớn nhất của tam giác $ABC$.\n'
        '\\item Với giá trị nhỏ nhất của $x$ tìm được ở câu a), hãy tính số đo ba góc và sắp xếp độ dài ba cạnh của $\\Delta ABC$ theo thứ tự từ bé đến lớn.\n'
        '\\end{enumEX}'
        % (s1, s2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng định lí tổng ba góc trong $\\Delta ABC$, ta có:\\\\\n'
        '$\\widehat{C} = 180^{\\circ} - (%s + %s)^{\\circ} = (%s)^{\\circ}$.\\\\\n'
        'Để $\\Delta ABC$ tồn tại và cạnh $BC$ là cạnh lớn nhất thì ba góc đều dương và góc đối diện $\\widehat{A}$ phải lớn nhất, tức là:\\\\\n'
        '$\\widehat{C} > 0 \\Rightarrow %s > 0 \\Rightarrow x < %s$;\\\\\n'
        '$\\widehat{A} > \\widehat{B} \\Rightarrow %s > %s \\Rightarrow x > %s$;\\\\\n'
        '$\\widehat{A} > \\widehat{C} \\Rightarrow %s > %s \\Rightarrow x > %s$.\\\\\n'
        'Kết hợp các điều kiện với $x \\in \\mathbb{Z}$ (và kiểm tra tại đây $\\widehat{B} > 0, \\widehat{A} > 0$), ta được $%s \\le x \\le %s$, tức là $x \\in \\{%s; %s; \\dots; %s\\}$.\n'
        '\\item Giá trị nguyên nhỏ nhất tìm được là $x = %s$.\\\\\n'
        'Khi $x = %s$, số đo ba góc của $\\Delta ABC$ lần lượt là:\\\\\n'
        '$\\widehat{A} = %s^{\\circ}$; $\\widehat{B} = %s^{\\circ}$; $\\widehat{C} = %s^{\\circ}$.\\\\\n'
        'Ta thấy $%s < %s < %s$ ($%s^{\\circ} < %s^{\\circ} < %s^{\\circ}$), nên theo định lí quan hệ giữa góc và cạnh đối diện, thứ tự độ dài ba cạnh từ bé đến lớn là: $%s < %s < %s$.\n'
        '\\end{enumEX}'
        % (s1, s2, sc,
           sc, fmt_frac_dec(dk_c_rhs),
           s1, s2, fmt_frac_dec(dk_ab_rhs),
           s1, sc, fmt_frac_dec(dk_ac_rhs),
           x_min, x_max, x_min, x_min + 1, x_max,
           x_min, x_min,
           a_val, b_val, c_val,
           pairs[0][1], pairs[1][1], pairs[2][1],
           pairs[0][0], pairs[1][0], pairs[2][0],
           pairs[0][2], pairs[1][2], pairs[2][2])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
