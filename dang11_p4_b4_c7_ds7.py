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

def bt_dang11_p4_b4_c7_ds7(self):
    # Dạng 11: Tìm tham số m, n để tích hai đa thức đồng thời khuyết hạng tử x^2 và x
    a = random.choice([-4, -3, -2, 2, 3, 4])
    b = random.choice([-5, -3, 3, 5])
    # (x^2 + a*x + b)*(x^2 + m*x + n)
    # He so x^3 = m + a; he so x^2 = n + a*m + b; he so x = a*n + b*m
    # Chọn sao cho hệ số của x^3 = 0 => m = -a, và hệ số x^2 = 0 => n = a^2 - b!
    m_ans = -a
    n_ans = a * a - b
    p_tex = fmt_poly({2: 1, 1: a, 0: b})
    res_poly = mul_poly_dicts({2: 1, 1: a, 0: b}, {2: 1, 1: m_ans, 0: n_ans})

    noidungcauhoi = ('Cho hai đa thức $P(x) = %s$ và $Q(x) = x^2 + mx + n$ (với $m, n$ là các hằng số).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tìm $m, n$ để đa thức tích $P(x) \\cdot Q(x)$ đồng thời không chứa hạng tử bậc $3$ và hạng tử bậc $2$.\n'
                     '\\item Viết dạng thu gọn của $P(x) \\cdot Q(x)$ với các giá trị $m, n$ vừa tìm được.\n'
                     '\\end{enumEX}' % p_tex)

    a_sub = '(%s)' % a if a < 0 else str(a)
    b_sub = '(%s)' % b if b < 0 else str(b)
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Khai triển tích $P(x) \\cdot Q(x)$:\\\\\n'
               '$P(x) \\cdot Q(x) = (%s)(x^2 + mx + n)$\\\\\n'
               '$= x^4 + (m + %s)x^3 + (n + %sm + %s)x^2 + (%sn + %sm)x + %sn$.\\\\\n'
               'Để tích không chứa $x^3$ và $x^2$, hệ số của chúng phải bằng $0$:\\\\\n'
               '- $m + %s = 0 \\Leftrightarrow m = %s$.\\\\\n'
               '- $n + %s \\cdot (%s) + %s = 0 \\Leftrightarrow n = %s$.\\\\\n'
               'Vậy $m = %s$ và $n = %s$.\n'
               '\\item Thay $m = %s$, $n = %s$ vào biểu thức trên ta được:\\\\\n'
               '$P(x) \\cdot Q(x) = %s$.\n'
               '\\end{enumEX}'
               % (p_tex, a_sub, a_sub, b_sub, a_sub, b_sub, b_sub,
                  a_sub, m_ans, a_sub, m_ans, b_sub, n_ans, m_ans, n_ans,
                  m_ans, n_ans, fmt_poly(res_poly)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
