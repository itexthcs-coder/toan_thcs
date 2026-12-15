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
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'biến cố chắc chắn'
    if not any(bools):
        return 'biến cố không thể'
    return 'biến cố ngẫu nhiên'

def bt_dang13_p4_b1_c8_ds7(self):
    # Dạng 13: Chọn đồng thời 2 số phân biệt từ tập S -> liệt kê và phân loại biến cố tổng, tích, hiệu
    S = random.choice([[1, 2, 3, 5], [1, 3, 5, 7], [2, 3, 5, 7]])
    pairs = [(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S))]
    pairs_tex = '; '.join('\\{%s; %s\\}' % (a, b) for a, b in pairs)
    t_sum = classify_ev([(a + b) % 2 == 0 for a, b in pairs])
    t_prod = classify_ev([is_prime(a * b) for a, b in pairs])
    noidungcauhoi = ('Chọn ngẫu nhiên đồng thời hai số phân biệt $a, b$ từ tập hợp $S = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Liệt kê tất cả các cặp hai số $\\{a; b\\}$ có thể chọn được.\n'
                     '\\item Phân loại và giải thích các biến cố:\\\\\n'
                     '- $M$: "Tổng $a + b$ là số chẵn";\\\\\n'
                     '- $N$: "Tích $a \\cdot b$ là số nguyên tố";\\\\\n'
                     '- $P$: "Chênh lệch $|a - b| \\ge 1$".\n'
                     '\\end{enumEX}' % fmt_set(S))

    n_reason = 'vì tích hai số tự nhiên phân biệt lớn hơn $1$ luôn là hợp số, nhưng nếu có cặp chứa số $1$ và một số nguyên tố thì $1 \\cdot p = p$ là số nguyên tố'
    if not any(is_prime(a * b) for a, b in pairs):
        n_reason = 'vì cả hai số trong mọi cặp đều lớn hơn $1$ nên tích $a \\cdot b$ luôn có ít nhất ba ước dương, không thể là số nguyên tố'
    else:
        n_reason = 'vì cặp $\\{%s; %s\\}$ có tích là số nguyên tố, còn cặp khác như $\\{%s; %s\\}$ có tích là hợp số' % (
            [p for p in pairs if is_prime(p[0]*p[1])][0][0],
            [p for p in pairs if is_prime(p[0]*p[1])][0][1],
            [p for p in pairs if not is_prime(p[0]*p[1])][0][0],
            [p for p in pairs if not is_prime(p[0]*p[1])][0][1],
        )
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Có $%s$ cặp hai số phân biệt có thể chọn được là: %s.\n'
               '\\item Phân loại các biến cố:\\\\\n'
               '- $M$ là \\textbf{%s} (kiểm tra tổng $a + b$ của từng cặp trong $%s$ cặp trên).\\\\\n'
               '- $N$ là \\textbf{%s} %s.\\\\\n'
               '- $P$ là \\textbf{biến cố chắc chắn} vì hai số được chọn luôn phân biệt nên chênh lệch $|a - b|$ luôn lớn hơn hoặc bằng $1$.\n'
               '\\end{enumEX}' % (len(pairs), pairs_tex, t_sum, len(pairs), t_prod, n_reason))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
