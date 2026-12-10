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

def bt_dang17_p4_b4_c7_ds7(self):
    # Dạng 17: Ứng dụng Hình học - Gấp hộp không nắp từ tấm bìa chữ nhật (có TikZ)
    a = random.choice([8, 10, 12])
    b = random.choice([4, 6])
    c = random.choice([1, 2])
    # Bìa dài (x + a), rộng (x + b), cắt góc vuông cạnh c => đáy hộp dài (x + a - 2c), rộng (x + b - 2c), cao c
    l_base = a - 2 * c
    w_base = b - 2 * c
    s_base = mul_poly_dicts({1: 1, 0: l_base}, {1: 1, 0: w_base})
    v_box = mul_poly_dicts({0: c}, s_base)
    x_ans = random.choice([8, 10, 12])
    perim_val = 2 * ((x_ans + l_base) + (x_ans + w_base))
    vol_val = eval_poly(v_box, x_ans)

    tikz_str = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,3.8);\n'
        '\\draw[line width=1pt, dashed] (0.7,0.7) rectangle (5.3,3.1);\n'
        '\\draw[line width=1pt] (0.7,0)--(0.7,0.7)--(0,0.7);\n'
        '\\draw[line width=1pt] (5.3,0)--(5.3,0.7)--(6,0.7);\n'
        '\\draw[line width=1pt] (0.7,3.8)--(0.7,3.1)--(0,3.1);\n'
        '\\draw[line width=1pt] (5.3,3.8)--(5.3,3.1)--(6,3.1);\n'
        '\\node[above] at (3,3.8) {$x + %s$};\n'
        '\\node[right] at (6,1.9) {$x + %s$};\n'
        '\\node[below] at (0.35,0) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (a, b, c)

    noidungcauhoi = ('Từ một tấm bìa hình chữ nhật có chiều dài $(x + %s)\\text{ cm}$ và chiều rộng $(x + %s)\\text{ cm}$ ($x > 0$), người ta cắt bỏ ở bốn góc bốn hình vuông có cùng độ dài cạnh là $%s\\text{ cm}$ rồi gấp lại để tạo thành một chiếc hộp không nắp (như hình vẽ).\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Lập đa thức $S(x)$ biểu thị diện tích đáy hộp và đa thức $V(x)$ biểu thị thể tích của chiếc hộp.\n'
                     '\\item Biết chu vi mặt đáy của chiếc hộp bằng $%s\\text{ cm}$. Hãy tìm $x$ và tính thể tích chiếc hộp.\n'
                     '\\end{enumEX}' % (a, b, c, tikz_str, perim_val))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Sau khi cắt bỏ bốn góc cạnh $%s\\text{ cm}$, đáy hộp là hình chữ nhật có chiều dài $(x + %s)\\text{ cm}$ và chiều rộng $(x + %s)\\text{ cm}$.\\\\\n'
               'Diện tích đáy hộp là: $S(x) = (x + %s)(x + %s) = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
               'Chiều cao của hộp là $%s\\text{ cm}$, nên thể tích hộp là: $V(x) = %s \\cdot (%s) = %s\\text{ (cm}^3\\text{)}$.\n'
               '\\item Chu vi mặt đáy của chiếc hộp là: $2[(x + %s) + (x + %s)] = 4x + %s$.\\\\\n'
               'Theo đề bài: $4x + %s = %s \\Leftrightarrow 4x = %s \\Leftrightarrow x = %s$.\\\\\n'
               'Thể tích của chiếc hộp khi đó là: $V(%s) = %s \\cdot (%s + %s) \\cdot (%s + %s) = %s\\text{ (cm}^3\\text{)}$.\n'
               '\\end{enumEX}'
               % (c, l_base, w_base, l_base, w_base, fmt_poly(s_base),
                  c, c, fmt_poly(s_base), fmt_poly(v_box),
                  l_base, w_base, 2 * (l_base + w_base),
                  2 * (l_base + w_base), perim_val, perim_val - 2 * (l_base + w_base), x_ans,
                  x_ans, c, x_ans, l_base, x_ans, w_base, vol_val))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
