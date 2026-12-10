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

def bt_dang15_p4_b4_c7_ds7(self):
    # Dạng 15: Chứng minh đẳng thức tích đa thức có quy luật và vận dụng tính tổng lũy thừa
    a = random.choice([2, 3])
    n_pow = random.choice([5, 6])
    # Chứng minh (x - 1)(x^3 + x^2 + x + 1) = x^4 - 1 hoặc tổng quát với a:
    # Ta chọn (x - 1)(x^3 + x^2 + x + 1) = x^4 - 1 (hoặc bậc 4: x^4 + x^3 + x^2 + x + 1 -> x^5 - 1)
    # Tổng S = 1 + a + a^2 + a^3 + ... + a^(n_pow - 1)
    # Với (x - 1)*(x^4 + x^3 + x^2 + x + 1) = x^5 - 1 (n_pow = 5) hoặc bậc 3 (n_pow = 4)
    p_sum = {d: 1 for d in range(n_pow)}
    q_fac = {1: 1, 0: -1}
    # tính giá trị S = (a^n_pow - 1) // (a - 1)
    s_val = (a ** n_pow - 1) // (a - 1)

    p_sum_tex = fmt_poly(p_sum)
    sum_terms = ' + '.join(['1' if d == 0 else ('%s' % a if d == 1 else '%s^%s' % (a, d)) for d in range(n_pow)])

    noidungcauhoi = ('Thực hiện các yêu cầu sau:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng minh đẳng thức $(x - 1)(%s) = x^%s - 1$.\n'
                     '\\item Áp dụng kết quả trên, hãy tính giá trị của tổng $S = %s$.\n'
                     '\\end{enumEX}' % (p_sum_tex, n_pow, sum_terms))

    t_x = fmt_poly({d + 1: 1 for d in range(n_pow)})
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Thực hiện phép nhân hai đa thức ở vế trái:\\\\\n'
               '$(x - 1)(%s) = x(%s) - 1 \\cdot (%s)$\\\\\n'
               '$= (%s) - (%s) = x^%s - 1$ (điều phải chứng minh).\n'
               '\\item Thay $x = %s$ vào đẳng thức vừa chứng minh ở câu a), ta được:\\\\\n'
               '$(%s - 1) \\cdot (%s) = %s^%s - 1$.\\\\\n'
               'Suy ra $%s \\cdot S = %s - 1 = %s \\Rightarrow S = \\dfrac{%s}{%s} = %s$.\n'
               '\\end{enumEX}'
               % (p_sum_tex, p_sum_tex, p_sum_tex,
                  t_x, p_sum_tex, n_pow,
                  a, a, sum_terms, a, n_pow,
                  a - 1, a ** n_pow, a ** n_pow - 1, a ** n_pow - 1, a - 1, s_val))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
