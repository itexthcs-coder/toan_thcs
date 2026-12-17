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

def bt_dang2_p4_b3_c9_hh7(self):
    a, b = random.choice([
        (Decimal('3.2'), Decimal('6.4')),
        (Decimal('2.5'), Decimal('5.8')),
        (Decimal('4.1'), Decimal('7.3')),
    ])
    diff_ab = b - a
    sum_ab = a + b
    c_min = int(diff_ab) + 1
    c_max = int(sum_ab)
    c_vals = list(range(c_min, c_max + 1))
    c_str = '; '.join(str(v) for v in c_vals)
    p_min = sum_ab + c_min
    p_max = sum_ab + c_max

    noidungcauhoi = (
        'Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Từ định lí bất đẳng thức tam giác, hãy chứng minh $AC - AB < BC < AC + AB$.\n'
        '\\item Biết độ dài cạnh $BC$ (tính theo $\\text{cm}$) là một số nguyên, hãy tìm tất cả các giá trị có thể có của $BC$ và tính chu vi nhỏ nhất, chu vi lớn nhất tương ứng của $\\Delta ABC$.\n'
        '\\end{enumEX}'
        % (fmt_num(a), fmt_num(b))
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng định lí bất đẳng thức tam giác cho $\\Delta ABC$:\\\\\\\\\n'
        '- Ta có $BC < AB + AC = AC + AB$ $(1)$.\\\\\n'
        '- Mặt khác $AB + BC > AC \\Rightarrow BC > AC - AB$ $(2)$.\\\\\n'
        'Kết hợp $(1)$ và $(2)$ suy ra $AC - AB < BC < AC + AB$.\n'
        '\\item Thay $AB = %s\\text{ cm}$ và $AC = %s\\text{ cm}$ vào bất đẳng thức trên, ta được:\\\\\\\\\n'
        '$%s - %s < BC < %s + %s \\Leftrightarrow %s < BC < %s$.\\\\\n'
        'Vì $BC \\in \\mathbb{Z}$ nên $BC \\in \\{%s\\}$ (đơn vị $\\text{cm}$).\\\\\n'
        'Chu vi nhỏ nhất của $\\Delta ABC$ là $%s + %s + %s = %s\\text{ cm}$.\\\\\n'
        'Chu vi lớn nhất của $\\Delta ABC$ là $%s + %s + %s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
        % (fmt_num(a), fmt_num(b), fmt_num(b), fmt_num(a), fmt_num(b), fmt_num(a), fmt_num(diff_ab), fmt_num(sum_ab),
           c_str, fmt_num(a), fmt_num(b), c_min, fmt_num(p_min), fmt_num(a), fmt_num(b), c_max, fmt_num(p_max))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
