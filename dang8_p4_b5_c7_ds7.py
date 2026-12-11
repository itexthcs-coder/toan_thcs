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

def bt_dang8_p4_b5_c7_ds7(self):
    # Dạng 8: Giải mã trò chơi tính nhẩm nhanh biểu thức chứa phép chia đa thức (Bài 7.40)
    a = random.choice([5, 7, 9])
    b = random.choice([3, 4, 5])
    f = random.choice([2, 3, 4])
    k_lin = random.choice([2, 3, 4])
    num_dict = {5: f * a, 4: -f * b, 3: -f * k_lin}
    a0 = random.choice([5, 7, 9])
    target = k_lin * random.choice([12, 15, 18])

    noidungcauhoi = ('Trong một trò chơi ở câu lạc bộ Toán học, chủ trò viết lên bảng biểu thức $P(x) = x^2(%sx - %s) - (%s) : %sx^2$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Rút gọn biểu thức $P(x)$ và giải thích bí quyết tính nhanh giá trị của $P(a)$ khi chủ trò đọc $a = %s$.\n'
                     '\\item Biết một bạn tính được $P(a) = %s$. Hãy tìm số $a$ mà chủ trò đã đọc.\n'
                     '\\end{enumEX}' % (a, b, fmt_poly(num_dict), f, a0, target))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Ta có $P(x) = (%sx^3 - %sx^2) - (%s) = %sx$.\\\\\n'
               'Bí quyết tính nhanh: chỉ cần lấy số $a$ nhân với $%s$. Khi $a = %s$, ta có ngay $P(%s) = %s \\cdot %s = %s$.\n'
               '\\item Từ $P(a) = %s \\Leftrightarrow %sa = %s \\Leftrightarrow a = %s$.\n'
               '\\end{enumEX}'
               % (a, b, fmt_poly({3: a, 2: -b, 1: -k_lin}), k_lin,
                  k_lin, a0, a0, k_lin, a0, k_lin * a0,
                  target, k_lin, target, target // k_lin))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
