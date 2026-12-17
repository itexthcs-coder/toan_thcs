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

def bt_dang15_p4_b3_c9_hh7(self):
    ab, ac, mod_n = random.choice([(4, 7, 3), (5, 8, 3), (4, 9, 5)])
    diff_ab = ac - ab
    sum_ab = ab + ac
    all_c = list(range(diff_ab + 1, sum_ab))
    all_str = '; '.join(str(v) for v in all_c)
    div_c = [c for c in all_c if (ab + ac + c) % mod_n == 0]
    c_min, c_max = div_c[0], div_c[-1]
    p_min, p_max = sum_ab + c_min, sum_ab + c_max

    pairs_min = sorted([(ab, 'BC', '\\widehat{C}'), (ac, 'AC', '\\widehat{B}'), (c_min, 'BC_val', '\\widehat{A}')])
    # Better sort explicitly with exact side names:
    p_min_s = sorted([(ab, 'AB', '\\widehat{C}'), (ac, 'AC', '\\widehat{B}'), (c_min, 'BC', '\\widehat{A}')], key=lambda t: t[0])

    noidungcauhoi = (
        'Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$, độ dài cạnh $BC$ (tính theo $\\text{cm}$) là một số nguyên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các giá trị có thể có của độ dài cạnh $BC$.\n'
        '\\item Trong các tam giác thu được ở câu a), tìm tam giác có chu vi chia hết cho $%s$ nhỏ nhất và lớn nhất (nêu chu vi đó), đồng thời sắp xếp ba góc của tam giác có chu vi nhỏ nhất vừa tìm được.\n'
        '\\end{enumEX}'
        % (ab, ac, mod_n)
    )

    # Check if p_min_s has equal lengths (e.g. ab == c_min -> isosceles!)
    if p_min_s[0][0] == p_min_s[1][0]:
        ang_ord = '$%s = %s < %s$' % (p_min_s[0][2], p_min_s[1][2], p_min_s[2][2])
    elif p_min_s[1][0] == p_min_s[2][0]:
        ang_ord = '$%s < %s = %s$' % (p_min_s[0][2], p_min_s[1][2], p_min_s[2][2])
    else:
        ang_ord = '$%s < %s < %s$' % (p_min_s[0][2], p_min_s[1][2], p_min_s[2][2])

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo bất đẳng thức tam giác: $%s - %s < BC < %s + %s \\Leftrightarrow %s < BC < %s$.\\\\\n'
        'Vì $BC \\in \\mathbb{Z}$ nên $BC \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\n'
        '\\item Chu vi tam giác là $%s + BC$. Để chu vi chia hết cho $%s$:\\\\\\\\\n'
        '- Giá trị nhỏ nhất là $BC = %s\\text{ cm}$ cho chu vi nhỏ nhất là $%s\\text{ cm}$.\\\\\n'
        '- Giá trị lớn nhất là $BC = %s\\text{ cm}$ cho chu vi lớn nhất là $%s\\text{ cm}$.\\\\\n'
        'Xét tam giác có chu vi nhỏ nhất ($AB = %s\\text{ cm}, AC = %s\\text{ cm}, BC = %s\\text{ cm}$): đối chiếu độ dài ba cạnh suy ra thứ tự ba góc là %s.\n'
        '\\end{enumEX}'
        % (ac, ab, ac, ab, diff_ab, sum_ab, all_str,
           sum_ab, mod_n, c_min, p_min, c_max, p_max,
           ab, ac, c_min, ang_ord)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
