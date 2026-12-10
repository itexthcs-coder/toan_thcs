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

def bt_dang12_p4_b4_c7_ds7(self):
    # Dạng 12: Chứng minh biểu thức tích chia hết cho k và tìm n nguyên để thỏa mãn điều kiện chia hết
    while True:
        k = random.choice([3, 4, 5])
        p = random.randint(2, 6)
        q = random.randint(2, 6)
        r = random.randint(-5, -1)
        s = p + q - r - k
        c0 = p * q - r * s
        if s != 0 and p != q and r != s and c0 != 0 and c0 % k == 0:
            break
    t_quot = c0 // k
    p1 = {1: 1, 0: p}; q1 = {1: 1, 0: q}
    p2 = {1: 1, 0: r}; q2 = {1: 1, 0: s}
    exp1 = mul_poly_dicts(p1, q1)
    exp2 = mul_poly_dicts(p2, q2)
    diff = add_poly_dicts(exp1, exp2, sign=-1)
    p_prime = random.choice([3, 5, 7])
    while p_prime == k:
        p_prime = random.choice([3, 5, 7])

    def fn(d):
        return fmt_poly(d, var='n')

    d_shift = t_quot + 1
    div_lin = fn({1: 1, 0: d_shift})
    divs = sorted([d for d in range(-k, k + 1) if d != 0 and k % abs(d) == 0])
    n_sols = sorted([d - d_shift for d in divs])
    noidungcauhoi = ('Cho biểu thức $A = (%s)(%s) - (%s)(%s)$ với $n \\in \\mathbb{Z}$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng minh rằng giá trị của biểu thức $A$ luôn chia hết cho $%s$ với mọi số nguyên $n$.\n'
                     '\\item Tìm tất cả các số nguyên $n$ để biểu thức $A$ chia hết cho $%s$ (với $%s \\neq 0$).\n'
                     '\\end{enumEX}'
                     % (fn(p1), fn(q1), fn(p2), fn(q2), k, div_lin, div_lin))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Khai triển từng tích và thu gọn:\\\\\n'
               '$A = (%s) - (%s) = %s = %s(%s)$.\\\\\n'
               'Vì $n \\in \\mathbb{Z}$ nên $(%s) \\in \\mathbb{Z}$, suy ra $A$ luôn chia hết cho $%s$ với mọi số nguyên $n$.\n'
               '\\item Ta biến đổi $A = %s(%s) = %s[(%s) - 1] = %s(%s) - %s$.\\\\\n'
               'Để $A$ chia hết cho $(%s)$ thì $%s$ phải chia hết cho $(%s)$, tức là $(%s)$ là ước của $%s$.\\\\\n'
               'Mà $\\text{Ư}(%s) = \\{%s\\}$. Giải các trường hợp tương ứng, ta tìm được $n \\in \\{%s\\}$.\n'
               '\\end{enumEX}'
               % (fn(exp1), fn(exp2), fn(diff), k, fn({1: 1, 0: t_quot}),
                  fn({1: 1, 0: t_quot}), k,
                  k, fn({1: 1, 0: t_quot}), k, div_lin, k, div_lin, k,
                  div_lin, k, div_lin, div_lin, k,
                  k, '; '.join(str(x) for x in divs), '; '.join(str(x) for x in n_sols)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
