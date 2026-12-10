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

def bt_dang19_p4_b4_c7_ds7(self):
    # Dạng 19: Ứng dụng Thực tế - Giải mã quy luật bài toán đoán tuổi
    a = random.choice([2, 3, 4])
    b = random.choice([1, 2, 3])
    c = random.choice([2, 3])
    # Kết quả 1: x(x + a); Kết quả 2: (x - b)(x + c)
    # H(x) = x(x + a) - (x - b)(x + c) = (a + b - c)x + bc
    coef_x = a + b - c
    while coef_x <= 0:
        a += 2
        coef_x = a + b - c
    const_bc = b * c
    age_true = random.randint(12, 16)
    k_res = coef_x * age_true + const_bc

    p1 = mul_poly_dicts({1: 1}, {1: 1, 0: a})
    p2 = mul_poly_dicts({1: 1, 0: -b}, {1: 1, 0: c})
    h_poly = add_poly_dicts(p1, p2, sign=-1)

    noidungcauhoi = ('Trong một chương trình giao lưu toán học, người dẫn chương trình đưa ra trò chơi đoán tuổi như sau: Em hãy lấy số tuổi $x$ của mình nhân với $(x + %s)$ để được kết quả thứ nhất; lấy $(x - %s)$ nhân với $(x + %s)$ để được kết quả thứ hai; rồi lấy kết quả thứ nhất trừ đi kết quả thứ hai và đọc kết quả cuối cùng.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Lập các đa thức biểu thị kết quả thứ nhất, kết quả thứ hai và rút gọn đa thức $H(x)$ biểu thị kết quả cuối cùng.\n'
                     '\\item Giải thích cách tìm tuổi $x$ từ kết quả cuối cùng $K$ và xác định tuổi của một bạn học sinh khi bạn đó đọc kết quả cuối cùng là $%s$.\n'
                     '\\end{enumEX}' % (a, b, c, k_res))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Kết quả thứ nhất là: $A(x) = x(x + %s) = %s$.\\\\\n'
               'Kết quả thứ hai là: $B(x) = (x - %s)(x + %s) = %s$.\\\\\n'
               'Kết quả cuối cùng là: $H(x) = A(x) - B(x) = (%s) - (%s) = %s$.\n'
               '\\item Để đoán tuổi $x$ từ kết quả $K$, ta chỉ cần lấy $K$ trừ đi $%s$ rồi chia cho $%s$, tức là $x = \\dfrac{K - %s}{%s}$.\\\\\n'
               'Với $K = %s$, số tuổi của bạn học sinh là: $x = \\dfrac{%s - %s}{%s} = %s$ (tuổi).\n'
               '\\end{enumEX}'
               % (a, fmt_poly(p1), b, c, fmt_poly(p2), fmt_poly(p1), fmt_poly(p2), fmt_poly(h_poly),
                  const_bc, coef_x, const_bc, coef_x, k_res, k_res, const_bc, coef_x, age_true))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
