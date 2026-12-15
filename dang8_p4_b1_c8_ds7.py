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

def bt_dang8_p4_b1_c8_ds7(self):
    # Dạng 8: Lập phân số a/b từ hai tập hợp A và B
    A = random.choice([[1, 2, 3], [1, 3, 4]])
    B = random.choice([[4, 5, 6], [5, 6, 7]])
    fracs_list = ['\\dfrac{%s}{%s}' % (a, b) for a in A for b in B]
    irred_list = ['\\dfrac{%s}{%s}' % (a, b) for a in A for b in B if math.gcd(a, b) == 1]
    red_list = ['\\dfrac{%s}{%s}' % (a, b) for a in A for b in B if math.gcd(a, b) > 1]
    noidungcauhoi = ('Lập phân số $\\dfrac{a}{b}$ bằng cách chọn ngẫu nhiên tử số $a \\in A = %s$ và mẫu số $b \\in B = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Liệt kê tất cả các phân số có thể lập được.\n'
                     '\\item Phân loại và giải thích các biến cố sau:\\\\\n'
                     '- $E_1$: "Phân số lập được lớn hơn $0$ và nhỏ hơn $1$";\\\\\n'
                     '- $E_2$: "Phân số lập được có giá trị là số nguyên";\\\\\n'
                     '- $E_3$: "Phân số lập được là phân số tối giản".\n'
                     '\\end{enumEX}' % (fmt_set(A), fmt_set(B)))

    t_e3 = classify_ev([math.gcd(a, b) == 1 for a in A for b in B])
    e3_desc = ('vì có phân số tối giản là $%s$ và phân số chưa tối giản là $%s$' % (irred_list[0], red_list[0])) if red_list else ('vì mọi cặp $(a; b)$ đều có $\\text{ƯCLN}(a, b) = 1$')
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Có tất cả $%s \\cdot %s = %s$ phân số lập được là: $\\{%s\\}$.\n'
               '\\item Phân loại từng biến cố:\\\\\n'
               '- $E_1$ là biến cố chắc chắn vì mọi $a \\in A$ và $b \\in B$ đều thoả mãn $0 < a < b$, suy ra $0 < \\dfrac{a}{b} < 1$.\\\\\n'
               '- $E_2$ là biến cố không thể vì $0 < \\dfrac{a}{b} < 1$ nên phân số không bao giờ là số nguyên.\\\\\n'
               '- $E_3$ là %s %s.\n'
               '\\end{enumEX}' % (len(A), len(B), len(fracs_list), '; '.join(fracs_list), t_e3, e3_desc))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
