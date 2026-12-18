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

def bt_dang8_p4_b1_c10_hh7(self):
    d = random.choice([2, 3])
    p = random.randint(3, 5)
    q = random.randint(2, p - 1)
    r_cnt = random.randint(2, 4)
    n_tot = p * q * r_cnt
    a = p * d
    b = q * d
    c = r_cnt * d
    v_nho = d ** 3
    V = n_tot * v_nho
    sxq = 2 * (a + b) * c
    stp = sxq + 2 * a * b

    noidungcauhoi = (
        '''Xếp khít $%s$ hình lập phương nhỏ giống nhau cạnh $%s\\text{ cm}$ thành một khối hình hộp chữ nhật gồm $%s$ lớp, mỗi lớp có $%s$ hàng và mỗi hàng có $%s$ hình lập phương nhỏ.
\\begin{enumEX}[a)]{1}
\\item Tìm ba kích thước (chiều dài, chiều rộng, chiều cao) của khối hình hộp chữ nhật thu được và tính thể tích của nó bằng hai cách.
\\item Tính diện tích xung quanh và diện tích toàn phần của khối hình hộp chữ nhật đó.
\\end{enumEX}'''
        % (str(n_tot), str(d), str(r_cnt), str(q), str(p))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Chiều dài $a = %s \\cdot %s = %s\\text{ cm}$; chiều rộng $b = %s \\cdot %s = %s\\text{ cm}$; chiều cao $c = %s \\cdot %s = %s\\text{ cm}$.\\\\
Cách 1 (dùng ba kích thước): $V = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.\\\\
Cách 2 (cộng thể tích các khối nhỏ): mỗi khối nhỏ có thể tích $%s^3 = %s\\text{ cm}^3$, nên $V = %s \\cdot %s = %s\\text{ cm}^3$.
\\item Diện tích xung quanh là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ cm}^2$.\\\\
Diện tích toàn phần là $S_{\\text{tp}} = %s + 2 \\cdot %s \\cdot %s = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(p), str(d), str(a), str(q), str(d), str(b), str(r_cnt), str(d), str(c), str(a), str(b), str(c), str(V), str(d), str(v_nho), str(n_tot), str(v_nho), str(V), str(a), str(b), str(c), str(sxq), str(sxq), str(a), str(b), str(stp))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
