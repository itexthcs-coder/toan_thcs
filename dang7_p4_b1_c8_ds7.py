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

def bt_dang7_p4_b1_c8_ds7(self):
    # Dạng 7: Tác động bổ sung phần tử và kết hợp chọn từ hai tập hợp S và T
    d = random.choice([3, 4, 5])
    S = [d, 2 * d, 3 * d, 4 * d]
    extra_bad = d + 1
    T = [2 * d, 3 * d, 5 * d]
    noidungcauhoi = ('Cho tập hợp $S = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng minh rằng khi chọn ngẫu nhiên một số $x \\in S$, biến cố $A$: "$x$ chia hết cho $%s$" là biến cố chắc chắn.\n'
                     '\\item Nếu bổ sung số $%s$ vào tập $S$ để được tập $S_1$, khi chọn ngẫu nhiên một số từ $S_1$ thì biến cố $A$ trở thành loại biến cố nào? Giải thích.\n'
                     '\\item Xét thêm tập hợp $T = %s$. Nếu chọn ngẫu nhiên $x \\in S$ và $y \\in T$, hãy phân loại biến cố "$x + y$ chia hết cho $%s$".\n'
                     '\\end{enumEX}' % (fmt_set(S), d, extra_bad, fmt_set(T), d))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Ta có $%s = %s \\cdot 1; %s = %s \\cdot 2; %s = %s \\cdot 3; %s = %s \\cdot 4$ đều là các bội của $%s$ nên đều chia hết cho $%s$. Do đó $A$ luôn xảy ra (biến cố chắc chắn).\n'
               '\\item Khi bổ sung $%s$, ta được $S_1 = %s$. Vì $%s$ chia hết cho $%s$ (biến cố xảy ra), còn $%s$ không chia hết cho $%s$ (biến cố không xảy ra) nên $A$ trở thành biến cố ngẫu nhiên.\n'
               '\\item Mọi $x \\in S$ và mọi $y \\in T$ đều chia hết cho $%s$ nên theo tính chất chia hết của một tổng, $x + y$ luôn chia hết cho $%s$. Vậy biến cố "$x + y$ chia hết cho $%s$" là biến cố chắc chắn.\n'
               '\\end{enumEX}' % (S[0], d, S[1], d, S[2], d, S[3], d, d, d, extra_bad, fmt_set(S + [extra_bad]), S[0], d, extra_bad, d, d, d, d))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
