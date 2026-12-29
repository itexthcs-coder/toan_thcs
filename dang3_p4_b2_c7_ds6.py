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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s.replace('.', ',')

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang3_p4_b2_c7_ds6(self):
    # Dạng 3: Phát hiện và sửa ba lỗi sai về nhân nhẩm 0,01, chia nhẩm 0,1 và quy tắc dấu ngoặc
    n1 = -Fraction(random.choice([4125, 5245, 6375]), 1000)
    err1 = n1 / 100
    ok1 = n1 * Fraction(1, 100)

    n2 = -Fraction(random.choice([2845, 31025]), 1000)
    err2 = n2 * Fraction(1, 10)
    ok2 = n2 / Fraction(1, 10)

    a3 = Fraction(random.choice([125, 145]), 10)
    b3 = Fraction(random.choice([34, 46]), 10)
    c3 = Fraction(random.choice([15, 25]), 10)
    err3 = a3 - b3 - c3
    ok3 = a3 - (b3 - c3)

    noidungcauhoi = ('''Trong bài kiểm tra, bạn Nam làm ba câu như sau:\\\\
(1) $(%s) \\cdot 0,01 = %s$;\\quad (2) $(%s) : 0,1 = %s$;\\quad (3) $%s - (%s - %s) = %s - %s - %s = %s$.
\\begin{enumEX}[a)]{1}
\\item Hãy chỉ ra lỗi sai ở mỗi câu (1), (2), (3) của bạn Nam.
\\item Trình bày lại lời giải đúng cho cả ba câu trên.
\\end{enumEX}''' % (
        _fmt_dec(n1), _fmt_dec(n1 * 100),
        _fmt_dec(n2), _fmt_dec(err2),
        _fmt_dec(a3), _fmt_dec(b3), _fmt_dec(c3), _fmt_dec(a3), _fmt_dec(b3), _fmt_dec(c3), _fmt_dec(err3)
    ))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chỉ ra các lỗi sai:\\\\
Câu (1): Bạn Nam dịch nhầm dấu phẩy sang phải $2$ hàng (thành nhân $100$), lẽ ra nhân với $0,01$ phải dịch sang trái $2$ hàng.\\\\
Câu (2): Bạn Nam dịch nhầm dấu phẩy sang trái $1$ hàng (thành nhân $0,1$), lẽ ra chia cho $0,1$ phải dịch sang phải $1$ hàng.\\\\
Câu (3): Khi bỏ ngoặc có dấu “$-$” đằng trước, bạn Nam quên đổi dấu số hạng $-%s$ thành $+%s$.
\\item Lời giải đúng:\\\\
(1) $(%s) \\cdot 0,01 = %s$.\\\\
(2) $(%s) : 0,1 = %s$.\\\\
(3) $%s - (%s - %s) = %s - %s + %s = %s$.
\\end{enumEX}''' % (
        _fmt_dec(c3), _fmt_dec(c3),
        _fmt_dec(n1), _fmt_dec(ok1),
        _fmt_dec(n2), _fmt_dec(ok2),
        _fmt_dec(a3), _fmt_dec(b3), _fmt_dec(c3), _fmt_dec(a3), _fmt_dec(b3), _fmt_dec(c3), _fmt_dec(ok3)
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
