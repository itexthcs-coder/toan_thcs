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

def bt_dang12_p4_b1_c8_ds7(self):
    # Dạng 12: Tự thiết lập tập hợp S thỏa mãn đồng thời 3 điều kiện phân loại biến cố
    d = random.choice([2, 3, 5])
    max_bound = 10 * d
    S_ex = [d, 2 * d, 3 * d, 4 * d]
    noidungcauhoi = ('Hãy thiết lập một tập hợp $S$ gồm đúng $4$ số tự nhiên phân biệt sao cho khi chọn ngẫu nhiên một số $x$ từ tập hợp $S$, cả ba điều kiện sau đều đồng thời thoả mãn:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Biến cố "$x$ là bội của $%s$" là biến cố chắc chắn;\n'
                     '\\item Biến cố "$x > %s$" là biến cố không thể;\n'
                     '\\item Nếu có thể, biến cố "$x$ chia hết cho $%s$" là biến cố ngẫu nhiên.\n'
                     '\\end{enumEX}'
                     'Giải thích vì sao tập hợp $S$ em chọn thoả mãn các điều kiện trên.' % (d, max_bound, 2 * d))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Chọn tập hợp mẫu gồm $4$ phần tử: $S = %s$ (mọi học sinh có thể chọn bộ $4$ bội khác của $%s$ không vượt quá $%s$ gồm cả bội của $%s$ và số không chia hết cho $%s$).\n'
               '\\item Kiểm tra ba điều kiện với $S = %s$:\\\\\n'
               '- Tất cả $4$ số đều là bội của $%s$ nên biến cố "$x$ là bội của $%s$" luôn xảy ra (chắc chắn).\\\\\n'
               '- Số lớn nhất trong $S$ là $%s \\le %s$ nên biến cố "$x > %s$" không bao giờ xảy ra (không thể).\n'
               '\\item Trong $S$ có số chia hết cho $%s$ (là $%s$) và có số không chia hết cho $%s$ (là $%s$) nên biến cố "$x$ chia hết cho $%s$" là biến cố ngẫu nhiên.\n'
               '\\end{enumEX}' % (fmt_set(S_ex), d, max_bound, 2 * d, 2 * d, fmt_set(S_ex), d, d, max(S_ex), max_bound, max_bound, 2 * d, S_ex[1], 2 * d, S_ex[0], 2 * d))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
