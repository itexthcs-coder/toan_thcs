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

def bt_dang4_p4_b1_c10_hh7(self):
    b = random.randint(2, 6)
    k = random.choice([2, 3])
    a = k * b
    c = random.randint(3, 8)
    p_day = 2 * (a + b)
    sxq = p_day * c
    stp = sxq + 2 * a * b
    V = a * b * c

    noidungcauhoi = (
        '''Một hình hộp chữ nhật có chu vi mặt đáy bằng $%s\\text{ cm}$ và chiều cao bằng $%s\\text{ cm}$. Biết chiều dài mặt đáy gấp $%s$ lần chiều rộng mặt đáy.
\\begin{enumEX}[a)]{1}
\\item Tính chiều dài và chiều rộng của mặt đáy.
\\item Tính diện tích xung quanh, diện tích toàn phần và thể tích của hình hộp chữ nhật đó.
\\end{enumEX}'''
        % (str(p_day), str(c), str(k))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Nửa chu vi mặt đáy (tổng chiều dài và chiều rộng) là $\\dfrac{%s}{2} = %s\\text{ cm}$.\\\\
Vì chiều dài gấp $%s$ lần chiều rộng nên tổng chiều dài và chiều rộng ứng với $%s + 1 = %s$ phần bằng nhau.\\\\
Do đó chiều rộng mặt đáy là $b = \\dfrac{%s}{%s} = %s\\text{ cm}$ và chiều dài mặt đáy là $a = %s \\cdot %s = %s\\text{ cm}$.
\\item Diện tích xung quanh là $S_{\\text{xq}} = %s \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích hai mặt đáy là $2 \\cdot %s \\cdot %s = %s\\text{ cm}^2$, nên diện tích toàn phần là $S_{\\text{tp}} = %s + %s = %s\\text{ cm}^2$.\\\\
Thể tích hình hộp chữ nhật là $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.
\\end{enumEX}'''
        % (str(p_day), str(a + b), str(k), str(k), str(k + 1), str(a + b), str(k + 1), str(b), str(k), str(b), str(a), str(p_day), str(c), str(sxq), str(a), str(b), str(2 * a * b), str(sxq), str(2 * a * b), str(stp), str(a), str(b), str(c), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
