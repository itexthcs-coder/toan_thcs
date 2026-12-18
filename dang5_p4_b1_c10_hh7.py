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

def bt_dang5_p4_b1_c10_hh7(self):
    a = random.randint(4, 10)
    c = random.randint(3, 9)
    while c == a:
        c = random.randint(3, 9)
    sxq = 4 * a * c
    s_day = a * a
    s5 = sxq + s_day
    V = s_day * c

    noidungcauhoi = (
        '''Một chiếc hộp không nắp dạng hình hộp chữ nhật (gồm $4$ mặt bên và $1$ mặt đáy) có mặt đáy là hình vuông cạnh $%s\\text{ cm}$ và diện tích xung quanh bằng $%s\\text{ cm}^2$.
\\begin{enumEX}[a)]{1}
\\item Tính chiều cao của chiếc hộp.
\\item Tính tổng diện tích của $5$ mặt ngoài chiếc hộp và thể tích của chiếc hộp đó.
\\end{enumEX}'''
        % (str(a), str(sxq))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Chu vi mặt đáy hình vuông là $4 \\cdot %s = %s\\text{ cm}$.\\\\
Chiều cao của chiếc hộp là $c = \\dfrac{S_{\\text{xq}}}{P_{\\text{đáy}}} = \\dfrac{%s}{%s} = %s\\text{ cm}$.
\\item Diện tích một mặt đáy là $%s^2 = %s\\text{ cm}^2$.\\\\
Vì hộp không nắp nên tổng diện tích $5$ mặt ngoài là $S_{\\text{xq}} + S_{\\text{đáy}} = %s + %s = %s\\text{ cm}^2$.\\\\
Thể tích của chiếc hộp là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\end{enumEX}'''
        % (str(a), str(4 * a), str(sxq), str(4 * a), str(c), str(a), str(s_day), str(sxq), str(s_day), str(s5), str(a), str(a), str(c), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
