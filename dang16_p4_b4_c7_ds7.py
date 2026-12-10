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

def bt_dang16_p4_b4_c7_ds7(self):
    # Dạng 16: Ứng dụng Hình học - Mảnh đất hình chữ nhật chia thành 4 ô trồng hoa bởi lối đi chữ thập (TikZ)
    a = random.choice([2, 3])
    b = random.choice([8, 10])
    c = random.choice([1, 2])
    d = random.choice([6, 8])
    w1 = random.choice([2, 3]) # bề rộng lối dọc (trừ vào chiều dài)
    w2 = random.choice([1, 2]) # bề rộng lối ngang (trừ vào chiều rộng)

    s_total = mul_poly_dicts({1: a, 0: b}, {1: c, 0: d})
    s_flower = mul_poly_dicts({1: a, 0: b - w1}, {1: c, 0: d - w2})
    s_path = add_poly_dicts(s_total, s_flower, sign=-1)
    x_ans = random.choice([4, 5, 6])
    path_val = eval_poly(s_path, x_ans)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6.4,3.8);\n'
        '\\draw[line width=1pt, dashed] (2.8,0)--(2.8,3.8) (3.6,0)--(3.6,3.8);\n'
        '\\draw[line width=1pt, dashed] (0,1.6)--(6.4,1.6) (0,2.2)--(6.4,2.2);\n'
        '\\node[above] at (3.2,3.8) {$%sx + %s$};\n'
        '\\node[left] at (0,1.9) {$%sx + %s$};\n'
        '\\node[below] at (3.2,0) {$%s\\text{ m}$};\n'
        '\\node[right] at (6.4,1.9) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a, b, c, d, w1, w2)

    noidungcauhoi = ('Một khu vườn hình chữ nhật có chiều dài $(%sx + %s)\\text{ m}$ và chiều rộng $(%sx + %s)\\text{ m}$ ($x > 0$). Người ta thiết kế hai lối đi cắt nhau hình chữ thập với bề rộng lần lượt là $%s\\text{ m}$ và $%s\\text{ m}$ (như hình vẽ), phần đất còn lại gồm $4$ ô hình chữ nhật dùng để trồng hoa.\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Lập đa thức $S_1(x)$ biểu thị diện tích phần đất trồng hoa (gợi ý: ghép $4$ ô thành một hình chữ nhật mới).\n'
                     '\\item Lập đa thức $S_2(x)$ biểu thị diện tích phần lối đi.\n'
                     '\\item Biết diện tích phần lối đi bằng $%s\\text{ m}^2$. Tính $x$.\n'
                     '\\end{enumEX}' % (a, b, c, d, w1, w2, tikz_str, path_val))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Khi ghép $4$ ô trồng hoa lại, ta được một hình chữ nhật có chiều dài $(%sx + %s)\\text{ m}$ và chiều rộng $(%sx + %s)\\text{ m}$.\\\\\n'
               'Do đó: $S_1(x) = (%sx + %s)(%sx + %s) = %s\\text{ (m}^2\\text{)}$.\n'
               '\\item Diện tích toàn bộ khu vườn là $S(x) = (%sx + %s)(%sx + %s) = %s\\text{ (m}^2\\text{)}$.\\\\\n'
               'Diện tích phần lối đi là: $S_2(x) = S(x) - S_1(x) = %s\\text{ (m}^2\\text{)}$.\n'
               '\\item Theo đề bài: $%s = %s \\Leftrightarrow %s = %s \\Leftrightarrow x = %s$.\n'
               '\\end{enumEX}'
               % (a, b - w1, c, d - w2, a, b - w1, c, d - w2, fmt_poly(s_flower),
                  a, b, c, d, fmt_poly(s_total), fmt_poly(s_path),
                  fmt_poly(s_path), path_val, fmt_poly([(s_path[1], 1)]), path_val - s_path[0], x_ans))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
