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

def bt_dang15_p4_b1_c10_hh7(self):
    n = random.randint(5, 8)
    p = random.randint(1, 3)
    q = random.randint(1, 3)
    r_val = random.randint(1, 3)
    v_big = n ** 3
    v_cut = p * q * r_val
    v_rem = v_big - v_cut
    stp_big = 6 * n * n

    noidungcauhoi = (
        '''Từ một khối gỗ hình lập phương cạnh $%s\\text{ cm}$, bác thợ mộc khoét bỏ ở một góc của khối lập phương đó một khối hình hộp chữ nhật có kích thước $%s\\text{ cm} \\times %s\\text{ cm} \\times %s\\text{ cm}$.
\\begin{enumEX}[a)]{1}
\\item Tính thể tích phần khối gỗ còn lại sau khi khoét.
\\item Hãy giải thích vì sao diện tích toàn phần của khối gỗ còn lại không thay đổi so với khối lập phương ban đầu, rồi tính diện tích toàn phần đó.
\\end{enumEX}'''
        % (str(n), str(p), str(q), str(r_val))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Thể tích khối gỗ hình lập phương ban đầu là $V_{\\text{lập phương}} = %s^3 = %s\\text{ cm}^3$.\\\\
Thể tích phần hình hộp chữ nhật bị khoét bỏ là $V_{\\text{khoét}} = %s \\cdot %s \\cdot %s = %s\\text{ cm}^3$.\\\\
Thể tích phần khối gỗ còn lại là $%s - %s = %s\\text{ cm}^3$.
\\item Khi khoét một khối hình hộp chữ nhật ở đỉnh góc của khối lập phương, phần bề mặt ngoài bị mất đi gồm đúng $3$ mặt hình chữ nhật kích thước $%s \\times %s$, $%s \\times %s$ và $%s \\times %s$.\\\\
Đồng thời ở phía bên trong chỗ khoét lại lộ ra đúng $3$ mặt mới nằm đối diện và có kích thước tương ứng hoàn toàn bằng $3$ mặt vừa mất ($%s \\times %s$, $%s \\times %s$ và $%s \\times %s$).\\\\
Do đó diện tích toàn phần của khối gỗ không đổi và bằng $S_{\\text{tp}} = 6 \\cdot %s^2 = %s\\text{ cm}^2$.
\\end{enumEX}'''
        % (str(n), str(v_big), str(p), str(q), str(r_val), str(v_cut), str(v_big), str(v_cut), str(v_rem), str(p), str(q), str(q), str(r_val), str(r_val), str(p), str(p), str(q), str(q), str(r_val), str(r_val), str(p), str(n), str(stp_big))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
