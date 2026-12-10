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

def bt_dang13_p4_b4_c7_ds7(self):
    # Dạng 13: Bài toán dãy 4 số tự nhiên liên tiếp (tích hai số giữa và tích hai số ngoài)
    d = random.choice([1, 2, 3])
    n_true = random.randint(5, 14)
    # 4 số: n, n+d, n+2d, n+3d
    # Tích hai số giữa: (n + d)(n + 2d) = n^2 + 3dn + 2d^2
    # Tích hai số ngoài: n(n + 3d) = n^2 + 3dn
    # Hiệu = 2*d^2 luôn không đổi!
    # Tích hai số cuối trừ tích hai số đầu: (n+2d)(n+3d) - n(n+d) = (n^2 + 5dn + 6d^2) - (n^2 + dn) = 4dn + 6d^2 = K
    diff_mid = 2 * d * d
    k_val = 4 * d * n_true + 6 * d * d
    nums = [n_true, n_true + d, n_true + 2 * d, n_true + 3 * d]

    noidungcauhoi = ('Cho bốn số tự nhiên cách đều nhau từng đôi một là $%s$ đơn vị (theo thứ tự tăng dần), đặt số nhỏ nhất là $n$ ($n \\in \\mathbb{N}$).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng minh rằng hiệu giữa tích của hai số ở giữa và tích của hai số ở ngoài cùng luôn là một hằng số bằng $%s$.\n'
                     '\\item Biết tích của hai số lớn nhất lớn hơn tích của hai số nhỏ nhất là $%s$. Hãy tìm bốn số tự nhiên đó.\n'
                     '\\end{enumEX}' % (d, diff_mid, k_val))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Bốn số tự nhiên theo thứ tự tăng dần là $n$, $n + %s$, $n + %s$, $n + %s$.\\\\\n'
               'Hiệu giữa tích hai số ở giữa và tích hai số ở ngoài cùng là:\\\\\n'
               '$(n + %s)(n + %s) - n(n + %s) = (n^2 + %sn + %s) - (n^2 + %sn) = %s$ (không đổi).\n'
               '\\item Theo giả thiết, hiệu giữa tích hai số lớn nhất và tích hai số nhỏ nhất bằng $%s$:\\\\\n'
               '$(n + %s)(n + %s) - n(n + %s) = %s$\\\\\n'
               '$\\Leftrightarrow (n^2 + %sn + %s) - (n^2 + %sn) = %s$\\\\\n'
               '$\\Leftrightarrow %sn + %s = %s \\Leftrightarrow %sn = %s \\Leftrightarrow n = %s$.\\\\\n'
               'Vậy bốn số tự nhiên cần tìm là $%s; %s; %s; %s$.\n'
               '\\end{enumEX}'
               % (d, 2 * d, 3 * d,
                  d, 2 * d, 3 * d, 3 * d, 2 * d * d, 3 * d, diff_mid,
                  k_val, 2 * d, 3 * d, d, k_val,
                  5 * d, 6 * d * d, d, k_val,
                  4 * d, 6 * d * d, k_val, 4 * d, k_val - 6 * d * d, n_true,
                  nums[0], nums[1], nums[2], nums[3]))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
