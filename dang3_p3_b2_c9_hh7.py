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

def bt_dang3_p3_b2_c9_hh7(self):
    # Dạng 3: Tìm tổng hai giá trị nguyên nhỏ nhất của x khi AM = kx + c là đường xiên và AH = h
    h, k, c, expr, x_min = random.choice([
        (7, 2, -1, '2x - 1', 5),
        (9, 3, -2, '3x - 2', 4),
        (11, 2, 1, '2x + 1', 6),
        (10, 4, -3, '4x - 3', 4),
    ])
    ans = x_min + (x_min + 1)
    kq_str = str(ans)
    rhs = Fraction(h - c, k)

    def fmt_fr(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        if fr.denominator in (2, 4, 5):
            return fmt_num(Decimal(str(fr.numerator / fr.denominator)))
        return fmt_num(fr)

    noidungcauhoi = ('Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH = %s\\text{ cm}$ ($H \\in d$) và đường xiên $AM = (%s)\\text{ cm}$ ($M \\in d, M \\neq H$) với $x$ là số nguyên. Tính tổng hai giá trị nguyên nhỏ nhất của $x$ để tồn tại đường xiên $AM$ thỏa mãn quan hệ giữa đường vuông góc và đường xiên.'
                     % (h, expr))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $AH$ là đường vuông góc còn $AM$ là đường xiên kẻ từ $A$ đến $d$ nên ta phải có $AM > AH$, tức là:\\\\\\\\\n'
               '$%s > %s \\Leftrightarrow %sx > %s \\Leftrightarrow x > %s$.\\\\\\\\\n'
               'Vì $x \\in \\mathbb{Z}$ nên hai giá trị nguyên nhỏ nhất của $x$ là $%s$ và $%s$.\\\\\\\\\n'
               'Tổng hai giá trị đó bằng $%s + %s = %s$.'
               % (expr, h, k, h - c, fmt_fr(rhs), x_min, x_min + 1, x_min, x_min + 1, ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
