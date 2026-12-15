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

def bt_dang1_p4_b1_c8_ds7(self):
    # Dạng 1: Phân loại và giải thích chi tiết các biến cố số học trên tập hợp số S
    S = random.choice([
        [2, 3, 4, 5, 6, 9],
        [3, 4, 5, 7, 8, 10],
        [2, 5, 6, 7, 9, 11],
    ])
    d = random.choice([2, 3])
    mx = max(S)
    primes = [v for v in S if is_prime(v)]
    non_primes = [v for v in S if not is_prime(v)]
    squares = [v for v in S if is_square(v)]
    non_squares = [v for v in S if not is_square(v)]
    divs = [v for v in S if v % d == 0]
    non_divs = [v for v in S if v % d != 0]

    t_a = classify_ev([is_prime(v) for v in S])
    t_b = classify_ev([is_square(v) for v in S])
    t_c = classify_ev([v % d == 0 for v in S])

    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Trong ba biến cố sau, biến cố nào là biến cố chắc chắn, biến cố không thể, biến cố ngẫu nhiên? Giải thích vì sao:\\\\\n'
                     '- $A$: "$x$ là số nguyên tố";\\\\\n'
                     '- $B$: "$x$ là số chính phương";\\\\\n'
                     '- $C$: "$x$ chia hết cho $%s$".\n'
                     '\\item Hãy nêu thêm một biến cố không thể gắn với phép thử trên và giải thích.\n'
                     '\\end{enumEX}' % (fmt_set(S), d))

    ex_b = ('vì trong $S$ có số chính phương là $%s$ và số không chính phương là $%s$' % (squares[0], non_squares[0])) if squares else ('vì trong $S$ không có số chính phương nào')
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Xét từng biến cố trên tập $S = %s$:\\\\\n'
               '- $A$ là \\textbf{%s} vì trong $S$ có số nguyên tố là $%s$ (khi đó $A$ xảy ra) và có số không phải nguyên tố là $%s$ (khi đó $A$ không xảy ra).\\\\\n'
               '- $B$ là \\textbf{%s} %s.\\\\\n'
               '- $C$ là \\textbf{%s} vì có số $%s$ chia hết cho $%s$ nhưng số $%s$ không chia hết cho $%s$.\n'
               '\\item Ví dụ biến cố không thể: "$x > %s$". Giải thích: Vì mọi phần tử của $S$ đều nhỏ hơn hoặc bằng $%s$ nên không bao giờ chọn được số lớn hơn $%s$.\n'
               '\\end{enumEX}' % (fmt_set(S), t_a, primes[0], non_primes[0], t_b, ex_b, t_c, divs[0], d, non_divs[0], d, mx, mx, mx))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
