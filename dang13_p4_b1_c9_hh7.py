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

def bt_dang13_p4_b1_c9_hh7(self):
    ab, ac = random.choice([(5, 9), (6, 10), (7, 12), (8, 13)])
    c_vals = list(range(ab + 1, ac))
    c_str = '; '.join(str(v) for v in c_vals)
    p_min = ab + ac + c_vals[0]
    p_max = ab + ac + c_vals[-1]

    noidungcauhoi = (
        'Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và số đo ba góc thỏa mãn $\\widehat{B} > \\widehat{A} > \\widehat{C}$. Biết độ dài cạnh $BC$ (tính theo $\\text{cm}$) là một số tự nhiên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dựa vào quan hệ giữa góc và cạnh đối diện, hãy tìm tất cả các giá trị có thể có của độ dài cạnh $BC$.\n'
        '\\item Tính chu vi nhỏ nhất và chu vi lớn nhất có thể có của $\\Delta ABC$ (kiểm tra rằng với các độ dài tìm được, tổng hai cạnh nhỏ hơn luôn lớn hơn cạnh lớn nhất).\n'
        '\\end{enumEX}'
        % (ab, ac)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABC$, đối diện với các góc $\\widehat{B}, \\widehat{A}, \\widehat{C}$ lần lượt là các cạnh $AC, BC, AB$.\\\\\n'
        'Vì $\\widehat{B} > \\widehat{A} > \\widehat{C}$, theo định lí quan hệ giữa góc và cạnh đối diện ta có $AC > BC > AB$.\\\\\n'
        'Thay $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$, ta được $%s < BC < %s$.\\\\\n'
        'Vì $BC$ là số tự nhiên nên $BC \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\n'
        '\\item Kiểm tra điều kiện tồn tại tam giác với cạnh lớn nhất $AC = %s\\text{ cm}$: với mọi $BC \\ge %s$, ta có $AB + BC \\ge %s + %s = %s > %s = AC$.\\\\\n'
        'Chu vi nhỏ nhất của $\\Delta ABC$ đạt được khi $BC = %s\\text{ cm}$:\\\\\n'
        '$P_{\\min} = %s + %s + %s = %s\\text{ cm}$.\\\\\n'
        'Chu vi lớn nhất của $\\Delta ABC$ đạt được khi $BC = %s\\text{ cm}$:\\\\\n'
        '$P_{\\max} = %s + %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (ab, ac, ab, ac, c_str,
           ac, c_vals[0], ab, c_vals[0], ab + c_vals[0], ac,
           c_vals[0], ab, ac, c_vals[0], p_min,
           c_vals[-1], ab, ac, c_vals[-1], p_max)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
