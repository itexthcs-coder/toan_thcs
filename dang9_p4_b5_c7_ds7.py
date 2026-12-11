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

def bt_dang9_p4_b5_c7_ds7(self):
    # Dạng 9: Phân tích lập luận đúng/sai về bậc của tổng hai đa thức và nêu ví dụ (Bài 7.46)
    a = random.choice([1, 2, 3, 5])
    # M(x) = x^3 + a
    # Bạn Tròn nói: M(x) có thể viết thành tổng của hai đa thức bậc hai.
    # Bạn Vuông nói: Không thể như thế được, nhưng có thể viết thành tổng hai đa thức bậc bốn.
    k4 = random.choice([2, 3])
    p_ex1 = {4: k4, 3: 1, 0: a + 1}
    p_ex2 = {4: -k4, 0: -1}

    noidungcauhoi = ('Hai bạn Tròn và Vuông tranh luận về đa thức $M(x) = x^3 + %s$ như sau:\\\\\n'
                     '- Bạn Tròn: "Đa thức $M(x) = x^3 + %s$ có thể viết được thành tổng của hai đa thức bậc hai."\\\\\n'
                     '- Bạn Vuông: "Không thể như thế được. Nhưng $M(x)$ có thể viết được thành tổng của hai đa thức bậc bốn."\\\\\n'
                     'Em hãy cho biết bạn nào nói đúng, giải thích vì sao và nêu một ví dụ minh họa.' % (a, a))

    loigiai = ('Bạn Vuông nói đúng, bạn Tròn nói sai. Giải thích:\\\\\n'
               '- Tổng của hai đa thức bậc hai có bậc tối đa là $2$, không thể xuất hiện hạng tử bậc $3$ ($x^3$), nên $M(x) = x^3 + %s$ không thể viết thành tổng của hai đa thức bậc hai.\\\\\n'
               '- Ngược lại, tổng của hai đa thức bậc bốn có thể triệt tiêu hạng tử bậc $4$ để cho kết quả là đa thức bậc $3$.\\\\\n'
               'Ví dụ minh họa: Chọn $A(x) = %s$ và $B(x) = %s$ (đều là hai đa thức bậc bốn), khi đó $A(x) + B(x) = x^3 + %s = M(x)$.'
               % (a, fmt_poly(p_ex1), fmt_poly(p_ex2), a))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
