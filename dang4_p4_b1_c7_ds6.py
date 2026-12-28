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

def bt_dang4_p4_b1_c7_ds6(self):
    # Dạng 4: Đưa phân số tối giản về số thập phân và đổi số thập phân âm về phân số tối giản
    pairs_to_dec = random.sample([(-3, 4, 25, 2), (-7, 20, 5, 2), (-9, 25, 4, 2), (-5, 8, 125, 3), (-11, 50, 2, 2)], 3)
    d_n1, d_d1, m1, p1 = pairs_to_dec[0]
    d_n2, d_d2, m2, p2 = pairs_to_dec[1]
    d_n3, d_d3, m3, p3 = pairs_to_dec[2]

    sd1 = _fmt_dec_int_p10(d_n1 * m1, p1)
    sd2 = _fmt_dec_int_p10(d_n2 * m2, p2)
    sd3 = _fmt_dec_int_p10(d_n3 * m3, p3)
    den1 = '1\\,000' if p1 == 3 else str(10 ** p1)
    den2 = '1\\,000' if p2 == 3 else str(10 ** p2)
    den3 = '1\\,000' if p3 == 3 else str(10 ** p3)

    # Decimals to simplified fractions
    cands_dec = [(-125, 2), (-24, 1), (-375, 2), (-45, 2), (-625, 3)]
    c1, c2 = random.sample(cands_dec, 2)
    sc1 = _fmt_dec_int_p10(c1[0], c1[1])
    sc2 = _fmt_dec_int_p10(c2[0], c2[1])
    f_c1 = Fraction(c1[0], 10 ** c1[1])
    f_c2 = Fraction(c2[0], 10 ** c2[1])
    dc1 = '1\\,000' if c1[1] == 3 else str(10 ** c1[1])
    dc2 = '1\\,000' if c2[1] == 3 else str(10 ** c2[1])

    noidungcauhoi = ('''Thực hiện các phép biến đổi sau:
\\begin{enumEX}[a)]{1}
\\item Đưa các phân số sau về phân số thập phân rồi viết dưới dạng số thập phân: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$.
\\item Viết các số thập phân âm sau dưới dạng phân số tối giản: $%s$; $%s$.
\\end{enumEX}''' % (d_n1, d_d1, d_n2, d_d2, d_n3, d_d3, sc1, sc2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Ta nhân cả tử và mẫu với thừa số thích hợp để có mẫu là lũy thừa của $10$:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s} = %s$;\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s} = %s$;\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s} = %s$.
\\item Đổi sang phân số thập phân rồi rút gọn về phân số tối giản:\\\\
$%s = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$;\\\\
$%s = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        d_n1, d_d1, d_n1, m1, d_d1, m1, d_n1 * m1, den1, sd1,
        d_n2, d_d2, d_n2, m2, d_d2, m2, d_n2 * m2, den2, sd2,
        d_n3, d_d3, d_n3, m3, d_d3, m3, d_n3 * m3, den3, sd3,
        sc1, c1[0], dc1, f_c1.numerator, f_c1.denominator,
        sc2, c2[0], dc2, f_c2.numerator, f_c2.denominator
    ))
    return _p4_wrap(noidungcauhoi, loigiai)
