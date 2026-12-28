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

def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang11_p4_b1_c7_ds6(self):
    # Dạng 11: Tìm các số thập phân âm nằm giữa hai số thập phân âm liền kề phần mười (mật độ số thập phân)
    ip = random.choice([2, 3, 5, 7, 8])
    d1 = random.choice([1, 2, 4, 5, 7])
    d2 = d1 + 1
    s_lo = '-%s,%s' % (ip, d2)
    s_hi = '-%s,%s' % (ip, d1)
    s_lo_pad = '-%s,%s0' % (ip, d2)
    s_hi_pad = '-%s,%s0' % (ip, d1)

    m1 = '-%s,%s2' % (ip, d1)
    m2 = '-%s,%s5' % (ip, d1)
    m3 = '-%s,%s8' % (ip, d1)
    # m2 = -ip,d1 5 = -(ip*100 + d1*10 + 5)/100 -> always divisible by 5 -> simplified den 20!
    num_m2 = -(ip * 100 + d1 * 10 + 5)
    fr_m2 = Fraction(num_m2, 100)

    noidungcauhoi = ('''Cho hai số thập phân âm $%s$ và $%s$.
\\begin{enumEX}[a)]{1}
\\item Giải thích vì sao hai số trên có thể viết lần lượt dưới dạng $%s$ và $%s$, từ đó tìm ba số thập phân âm nằm giữa $%s$ và $%s$.
\\item Viết số ở chính giữa trong ba số vừa tìm được dưới dạng phân số thập phân và phân số tối giản.
\\end{enumEX}''' % (s_lo, s_hi, s_lo_pad, s_hi_pad, s_lo, s_hi))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Khi viết thêm chữ số $0$ vào tận cùng bên phải phần thập phân, giá trị của số thập phân không đổi, nên $%s = %s$ và $%s = %s$.\\\\
Vì $%s < %s < %s < %s < %s$ nên ba số thập phân âm nằm giữa $%s$ và $%s$ có thể chọn là: $%s$; $%s$; $%s$.
\\item Chọn số $%s$. Ta có $%s = \\dfrac{%s}{100} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        s_lo, s_lo_pad, s_hi, s_hi_pad,
        s_hi_pad[1:], m1[1:], m2[1:], m3[1:], s_lo_pad[1:], s_lo, s_hi, m3, m2, m1,
        m2, m2, num_m2, fr_m2.numerator, fr_m2.denominator
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
