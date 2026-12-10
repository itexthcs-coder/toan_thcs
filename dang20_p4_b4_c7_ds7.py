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

def bt_dang20_p4_b4_c7_ds7(self):
    # Dạng 20: Ứng dụng Kinh doanh - Lập đa thức doanh thu trước và sau khuyến mãi (có bảng tabular)
    while True:
        a = random.choice([1, 2])
        b = random.choice([5, 6, 8])
        c = random.choice([4, 5, 6])
        d = random.choice([10, 12, 15])
        p_disc = random.choice([1, 2])
        q_inc = random.choice([5, 6, 8])
        r1 = mul_poly_dicts({1: a, 0: b}, {1: c, 0: d})
        r2 = mul_poly_dicts({1: a, 0: b - p_disc}, {1: c, 0: d + q_inc})
        diff = add_poly_dicts(r2, r1, sign=-1)
        if diff.get(1, 0) > 0:
            break
    x_ans = random.choice([2, 3, 4])
    diff_val = eval_poly(diff, x_ans)
    price_init = a * x_ans + b

    tab_tex = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|}\n'
        '\\hline\n'
        '\\textbf{Phương án} & \\textbf{Giá bán (triệu đồng/chiếc)} & \\textbf{Số lượng bán (chiếc)} \\\\ \n'
        '\\hline\n'
        'Dự kiến ban đầu & $%s$ & $%s$ \\\\ \n'
        '\\hline\n'
        'Khuyến mãi & $%s$ & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (fmt_poly({1: a, 0: b}), fmt_poly({1: c, 0: d}),
         fmt_poly({1: a, 0: b - p_disc}), fmt_poly({1: c, 0: d + q_inc}))

    noidungcauhoi = ('Một siêu thị điện máy lập bảng dự kiến doanh thu bán máy lọc nước trong tháng với biến $x > 0$ như sau:\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Lập đa thức biểu thị doanh thu dự kiến $R_1(x)$ và doanh thu khi khuyến mãi $R_2(x)$ (đơn vị: triệu đồng).\n'
                     '\\item Tìm đa thức $\\Delta R(x) = R_2(x) - R_1(x)$ biểu thị mức chênh lệch doanh thu.\n'
                     '\\item Biết doanh thu khi khuyến mãi tăng thêm đúng $%s$ triệu đồng so với dự kiến. Tính giá bán dự kiến ban đầu của một chiếc máy lọc nước.\n'
                     '\\end{enumEX}' % (tab_tex, diff_val))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Doanh thu dự kiến là: $R_1(x) = (%s)(%s) = %s$ (triệu đồng).\\\\\n'
               'Doanh thu khi khuyến mãi là: $R_2(x) = (%s)(%s) = %s$ (triệu đồng).\n'
               '\\item Mức chênh lệch doanh thu là:\\\\\n'
               '$\\Delta R(x) = R_2(x) - R_1(x) = (%s) - (%s) = %s$ (triệu đồng).\n'
               '\\item Theo đề bài: $%s = %s \\Leftrightarrow %s = %s \\Leftrightarrow x = %s$.\\\\\n'
               'Vậy giá bán dự kiến ban đầu của một chiếc máy lọc nước là $%s$ triệu đồng.\n'
               '\\end{enumEX}'
               % (fmt_poly({1: a, 0: b}), fmt_poly({1: c, 0: d}), fmt_poly(r1),
                  fmt_poly({1: a, 0: b - p_disc}), fmt_poly({1: c, 0: d + q_inc}), fmt_poly(r2),
                  fmt_poly(r2), fmt_poly(r1), fmt_poly(diff),
                  fmt_poly(diff), diff_val, fmt_poly([(diff[1], 1)]), diff_val - diff.get(0, 0), x_ans, price_init))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
