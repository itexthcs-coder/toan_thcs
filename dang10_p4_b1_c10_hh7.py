# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang10_p4_b1_c10_hh7(self):
    combos = [
        (8, 6, 5, 10, 4, 6),
        (10, 6, 7, 14, 5, 6),
        (15, 4, 6, 10, 4, 9),
        (14, 6, 5, 12, 5, 7),
        (12, 5, 6, 9, 4, 10)
    ]
    a1, b1, c1, a2, b2, c2 = random.choice(combos)
    V = a1 * b1 * c1
    sxq1 = 2 * (a1 + b1) * c1
    stp1 = sxq1 + 2 * a1 * b1
    sxq2 = 2 * (a2 + b2) * c2
    if sxq1 > sxq2:
        cmp_str = 'Diện tích xung quanh của $(H_1)$ lớn hơn của $(H_2)$ (hơn $%s\\text{ cm}^2$).' % str(sxq1 - sxq2)
    elif sxq1 < sxq2:
        cmp_str = 'Diện tích xung quanh của $(H_1)$ nhỏ hơn của $(H_2)$ (kém $%s\\text{ cm}^2$).' % str(sxq2 - sxq1)
    else:
        cmp_str = 'Diện tích xung quanh của hai hình bằng nhau (cùng bằng $%s\\text{ cm}^2$).' % str(sxq1)

    noidungcauhoi = (
        '''Cho hai hình hộp chữ nhật $(H_1)$ và $(H_2)$ có thể tích bằng nhau. Biết $(H_1)$ có chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$, chiều cao $%s\\text{ cm}$; còn $(H_2)$ có mặt đáy dài $%s\\text{ cm}$ và rộng $%s\\text{ cm}$.
\\begin{enumEX}[a)]{1}
\\item Tính thể tích và diện tích toàn phần của hình hộp chữ nhật $(H_1)$.
\\item Tính chiều cao của hình hộp chữ nhật $(H_2)$ và so sánh diện tích xung quanh của hai hình $(H_1)$ và $(H_2)$.
\\end{enumEX}'''
        % (str(a1), str(b1), str(c1), str(a2), str(b2))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Thể tích của $(H_1)$ là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.\\\\
Diện tích xung quanh của $(H_1)$ là $S_{\\text{xq}}(H_1) = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích toàn phần của $(H_1)$ là $S_{\\text{tp}}(H_1) = %s + 2 \\cdot %s \\cdot %s = %s\\text{ cm}^2$.
\\item Diện tích mặt đáy của $(H_2)$ là $%s \\cdot %s = %s\\text{ cm}^2$.\\\\
Vì $V(H_2) = V(H_1) = %s\\text{ cm}^3$ nên chiều cao của $(H_2)$ là $c_2 = \\dfrac{%s}{%s} = %s\\text{ cm}$.\\\\
Diện tích xung quanh của $(H_2)$ là $S_{\\text{xq}}(H_2) = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.\\\\
%s
\\end{enumEX}'''
        % (str(a1), str(b1), str(c1), str(V), str(a1), str(b1), str(c1), str(sxq1), str(sxq1), str(a1), str(b1), str(stp1), str(a2), str(b2), str(a2 * b2), str(V), str(V), str(a2 * b2), str(c2), str(a2), str(b2), str(c2), str(sxq2), cmp_str)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
