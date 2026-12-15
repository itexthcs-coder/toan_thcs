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

def bt_dang9_p4_b1_c8_ds7(self):
    # Dạng 9: Nghiệm của phương trình và dấu biểu thức đại số với biến cố
    r1 = random.choice([1, 2, 3])
    r2 = random.choice([4, 5, 6])
    extra = r2 + 2
    S = [r1, r2, extra]
    c_pos = random.choice([1, 4, 9])
    b_coef = r1 + r2
    c_coef = r1 * r2
    noidungcauhoi = ('Cho hai biểu thức $P(x) = (x - %s)(x - %s)$ và $Q(x) = x^2 + %s$. Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính giá trị của $P(x)$ tại từng phần tử của $S$, từ đó xác định loại của biến cố "$P(x) = 0$" trên $S$.\n'
                     '\\item Chứng minh rằng biến cố "$Q(x) = 0$" là biến cố không thể không chỉ trên $S$ mà với mọi giá trị nguyên của $x$.\n'
                     '\\end{enumEX}' % (r1, r2, c_pos, fmt_set(S)))

    p_ex = (extra - r1) * (extra - r2)
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Tính các giá trị:\\\\\n'
               '- Tại $x = %s$: $P(%s) = 0$;\\\\\n'
               '- Tại $x = %s$: $P(%s) = 0$;\\\\\n'
               '- Tại $x = %s$: $P(%s) = (%s - %s)(%s - %s) = %s \\neq 0$.\\\\\n'
               'Vì biến cố xảy ra tại $x = %s; %s$ nhưng không xảy ra tại $x = %s$ nên biến cố "$P(x) = 0$" là biến cố ngẫu nhiên.\n'
               '\\item Với mọi $x \\in \\mathbb{Z}$, ta luôn có $x^2 \\ge 0 \\Rightarrow Q(x) = x^2 + %s \\ge %s > 0$.\\\\\n'
               'Vậy không tồn tại giá trị nguyên nào của $x$ để $Q(x) = 0$, do đó "$Q(x) = 0$" luôn là biến cố không thể.\n'
               '\\end{enumEX}' % (r1, r1, r2, r2, extra, extra, extra, r1, extra, r2, p_ex, r1, r2, extra, c_pos, c_pos))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
