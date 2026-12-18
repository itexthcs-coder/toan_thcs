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

def bt_dang12_p4_b1_c10_hh7(self):
    d = random.randint(4, 9)
    a, b, c = d + 2, d, d - 2
    L = 12 * d
    v_hlp = d ** 3
    v_hhcn = a * b * c
    stp_hlp = 6 * d * d
    stp_hhcn = 2 * (a * b + b * c + c * a)

    noidungcauhoi = (
        '''Cho một hình hộp chữ nhật có ba kích thước lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$ và một hình lập phương có tổng độ dài $12$ cạnh bằng tổng độ dài $12$ cạnh của hình hộp chữ nhật đó.
\\begin{enumEX}[a)]{1}
\\item Tính độ dài cạnh của hình lập phương và so sánh thể tích của hai hình.
\\item Tính và so sánh diện tích toàn phần của hai hình đó.
\\end{enumEX}'''
        % (str(a), str(b), str(c))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Tổng độ dài $12$ cạnh của hình hộp chữ nhật là $4(%s + %s + %s) = %s\\text{ cm}$.\\\\
Độ dài mỗi cạnh của hình lập phương là $\\dfrac{%s}{12} = %s\\text{ cm}$.\\\\
Thể tích hình lập phương là $V_1 = %s^3 = %s\\text{ cm}^3$; thể tích hình hộp chữ nhật là $V_2 = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.\\\\
Vậy thể tích hình lập phương lớn hơn thể tích hình hộp chữ nhật là $%s - %s = %s\\text{ cm}^3$.
\\item Diện tích toàn phần của hình lập phương là $S_1 = 6 \\cdot %s^2 = %s\\text{ cm}^2$.\\\\
Diện tích toàn phần của hình hộp chữ nhật là $S_2 = 2(%s \\cdot %s + %s \\cdot %s + %s \\cdot %s) = %s\\text{ cm}^2$.\\\\
Vậy diện tích toàn phần của hình lập phương lớn hơn của hình hộp chữ nhật là $%s - %s = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(a), str(b), str(c), str(L), str(L), str(d), str(d), str(v_hlp), str(a), str(b), str(c), str(v_hhcn), str(v_hlp), str(v_hhcn), str(v_hlp - v_hhcn), str(d), str(stp_hlp), str(a), str(b), str(b), str(c), str(c), str(a), str(stp_hhcn), str(stp_hlp), str(stp_hhcn), str(stp_hlp - stp_hhcn))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
