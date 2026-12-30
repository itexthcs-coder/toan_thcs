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
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if abs(val) < 1e-12:
            return '0'
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    return str(val)

def fmt_poly(terms, var='x'):
    if isinstance(terms, dict):
        items = sorted(terms.items(), key=lambda kv: -kv[0])
        seq = [(c, d) for d, c in items]
    else:
        seq = list(terms)
    res = []
    for coef, deg in seq:
        if coef == 0:
            continue
        if isinstance(coef, Fraction):
            num, den = coef.numerator, coef.denominator
            is_neg = num < 0
            abs_num = abs(num)
            if den == 1:
                c_str = str(abs_num)
            else:
                c_str = '\\dfrac{%s}{%s}' % (abs_num, den)
            is_one = (abs_num == 1 and den == 1)
        elif isinstance(coef, Decimal):
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = fmt_num(abs_c)
            is_one = (abs_c == 1)
        elif isinstance(coef, float):
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = fmt_num(abs_c)
            is_one = (abs(abs_c - 1.0) < 1e-9)
        else:
            is_neg = coef < 0
            abs_c = abs(coef)
            c_str = str(abs_c)
            is_one = (abs_c == 1)
        if deg == 0:
            term_body = c_str
        elif deg == 1:
            term_body = var if is_one else '%s%s' % (c_str, var)
        else:
            term_body = '%s^%s' % (var, deg) if is_one else '%s%s^%s' % (c_str, var, deg)
        if not res:
            res.append(('-%s' % term_body) if is_neg else term_body)
        else:
            res.append(('- %s' % term_body) if is_neg else ('+ %s' % term_body))
    return ' '.join(res) if res else '0'

def fmt_factor(s):
    if s.startswith('-'):
        return '(%s)' % s
    return s

def mul_poly_dicts(p, q):
    res = {}
    for dp, cp in p.items():
        for dq, cq in q.items():
            d = dp + dq
            res[d] = res.get(d, 0) + cp * cq
    return {d: c for d, c in res.items() if c != 0}

def add_poly_dicts(p, q, sign=1):
    res = {}
    for d in set(p) | set(q):
        v = p.get(d, 0) + sign * q.get(d, 0)
        if v != 0:
            res[d] = v
    return res

def eval_poly(p, x0):
    return sum(c * (x0 ** d) for d, c in p.items())

def bt_dang3_p4_b4_c7_ds7(self):
    # Dạng 3: Rút gọn biểu thức chứa phép nhân đa thức có hệ số phân số và số thập phân
    f_cfgs = [
        (Fraction(3, 2), Fraction(-2, 3), 2, Fraction(5, 3), Fraction(6, 5)),
        (Fraction(4, 3), Fraction(-3, 4), 3, Fraction(5, 2), Fraction(4, 5)),
        (Fraction(5, 2), Fraction(-2, 5), 2, Fraction(3, 2), Fraction(4, 3)),
    ]
    k1, b1, c1, k2, c2 = random.choice(f_cfgs)
    fp1 = {2: Fraction(1), 1: b1, 0: Fraction(c1)}
    fp2 = {1: Fraction(1), 0: c2}
    ft1 = mul_poly_dicts({1: k1}, fp1)
    ft2 = mul_poly_dicts({2: k2}, fp2)
    fres = add_poly_dicts(ft1, ft2, sign=-1)

    d_cfgs = [
        (Decimal('-1.2'), Decimal('2.5'), Decimal('-2'), Decimal('1.5'), Decimal('0.5'), Decimal('4'), Decimal('-2')),
        (Decimal('-0.5'), Decimal('4.2'), Decimal('-3'), Decimal('1.6'), Decimal('0.4'), Decimal('2.5'), Decimal('-5')),
        (Decimal('1.5'), Decimal('2.4'), Decimal('-1.2'), Decimal('2'), Decimal('-0.5'), Decimal('3.2'), Decimal('-4')),
    ]
    da1, dc3, dc2, dc0, da2, de2, de0 = random.choice(d_cfgs)
    dp1 = {3: dc3, 2: dc2, 0: dc0}
    dp2 = {2: de2, 0: de0}
    dt1 = mul_poly_dicts({2: da1}, dp1)
    dt2 = mul_poly_dicts({3: da2}, dp2)
    dres = add_poly_dicts(dt1, dt2, sign=1)

    noidungcauhoi = ('Rút gọn các biểu thức sau:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item $A(x) = %sx\\left(%s\\right) - %sx^2\\left(%s\\right)$.\n'
                     '\\item $B(x) = %s\\left(%s\\right) + %s\\left(%s\\right)$.\n'
                     '\\end{enumEX}'
                     % (fmt_num(k1), fmt_poly(fp1), fmt_num(k2), fmt_poly(fp2),
                        fmt_factor(fmt_poly([(da1, 2)])), fmt_poly(dp1),
                        fmt_factor(fmt_poly([(da2, 3)])), fmt_poly(dp2)))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item $A(x) = \\left(%s\\right) - \\left(%s\\right) = %s$.\n'
               '\\item $B(x) = \\left(%s\\right) + \\left(%s\\right) = %s$.\n'
               '\\end{enumEX}'
               % (fmt_poly(ft1), fmt_poly(ft2), fmt_poly(fres),
                  fmt_poly(dt1), fmt_poly(dt2), fmt_poly(dres)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
