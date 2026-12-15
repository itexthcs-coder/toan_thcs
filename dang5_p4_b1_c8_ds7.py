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

def bt_dang5_p4_b1_c8_ds7(self):
    # Dạng 5: Tìm tất cả các giá trị nguyên của tham số m theo 3 loại biến cố
    S = sorted(random.sample(range(2, 14), 4))
    mn, mx = S[0], S[-1]
    T = random.choice([10, 12, 15])
    # x + m > T => chắc chắn khi mn + m > T <=> m >= T - mn + 1
    # không thể khi mx + m <= T <=> m <= T - mx
    m_cert = T - mn + 1
    m_imp = T - mx
    L = m_imp - 2
    R = m_cert + 2
    rand_ms = list(range(m_imp + 1, m_cert))
    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$. Cho tham số nguyên $m$ thoả mãn $%s \\le m \\le %s$ và xét biến cố $E$: "$x + m > %s$". Hãy tìm tất cả các giá trị của $m$ để:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item $E$ là biến cố chắc chắn.\n'
                     '\\item $E$ là biến cố không thể.\n'
                     '\\item $E$ là biến cố ngẫu nhiên.\n'
                     '\\end{enumEX}' % (fmt_set(S), L, R, T))

    cert_ms = list(range(m_cert, R + 1))
    imp_ms = list(range(L, m_imp + 1))
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Để $E$ là biến cố chắc chắn thì mọi $x \\in S$ đều thoả mãn $x + m > %s$. Điều này xảy ra khi phần tử nhỏ nhất thoả mãn: $%s + m > %s \\Leftrightarrow m > %s$.\\\\\n'
               'Kết hợp với $m \\in \\mathbb{Z}$ và $%s \\le m \\le %s$, ta được $m \\in %s$.\n'
               '\\item Để $E$ là biến cố không thể thì không có $x \\in S$ nào thoả mãn $x + m > %s$, tức là với phần tử lớn nhất ta vẫn có $%s + m \\le %s \\Leftrightarrow m \\le %s$.\\\\\n'
               'Kết hợp với $%s \\le m \\le %s$, ta được $m \\in %s$.\n'
               '\\item $E$ là biến cố ngẫu nhiên với các giá trị nguyên $m$ còn lại trong đoạn $[%s; %s]$, tức là $%s < m < %s$, hay $m \\in %s$.\n'
               '\\end{enumEX}'
               % (T, mn, T, T - mn, L, R, fmt_set(cert_ms), T, mx, T, T - mx, L, R, fmt_set(imp_ms), L, R, m_imp, m_cert, fmt_set(rand_ms)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
