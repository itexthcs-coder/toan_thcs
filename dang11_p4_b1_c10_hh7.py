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

def bt_dang11_p4_b1_c10_hh7(self):
    a_m = random.choice([1.2, 1.5, 2.0])
    a_dm = int(round(a_m * 10))
    b_cm = random.choice([50, 60, 80, 100])
    b_dm = b_cm // 10
    c_dm = random.randint(4, 10)
    V_lit = a_dm * b_dm * c_dm
    sxq = 2 * (a_dm + b_dm) * c_dm
    stp = sxq + 2 * a_dm * b_dm
    a_ms = fmt_num(a_m)

    noidungcauhoi = (
        '''Một hình hộp chữ nhật có thể tích bằng $%s$ lít, chiều dài bằng $%s\\text{ m}$ và chiều rộng bằng $%s\\text{ cm}$.
\\begin{enumEX}[a)]{1}
\\item Đổi chiều dài, chiều rộng về đơn vị đêximét và tính chiều cao của hình hộp chữ nhật đó theo đơn vị đêximét.
\\item Tính diện tích xung quanh và diện tích toàn phần của hình hộp chữ nhật đó theo đơn vị $\\text{dm}^2$.
\\end{enumEX}'''
        % (str(V_lit), a_ms, str(b_cm))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Đổi đơn vị: $%s\\text{ m} = %s\\text{ dm}$; $%s\\text{ cm} = %s\\text{ dm}$; $%s$ lít $= %s\\text{ dm}^3$.\\\\
Diện tích mặt đáy là $%s \\cdot %s = %s\\text{ dm}^2$.\\\\
Chiều cao của hình hộp chữ nhật là $c = \\dfrac{%s}{%s} = %s\\text{ dm}$.
\\item Diện tích xung quanh là $S_{\\text{xq}} = 2(%s + %s) \\cdot %s = %s\\text{ dm}^2$.\\\\
Diện tích toàn phần là $S_{\\text{tp}} = %s + 2 \\cdot %s = %s\\text{ dm}^2$.
\\end{enumEX}'''
        % (a_ms, str(a_dm), str(b_cm), str(b_dm), str(V_lit), str(V_lit), str(a_dm), str(b_dm), str(a_dm * b_dm), str(V_lit), str(a_dm * b_dm), str(c_dm), str(a_dm), str(b_dm), str(c_dm), str(sxq), str(sxq), str(a_dm * b_dm), str(stp))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
