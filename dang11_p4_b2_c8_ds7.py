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

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def bt_dang11_p4_b2_c8_ds7(self):
    # Dạng 11: Biện luận tham số nguyên m gắn với xác suất bằng 0, bằng 1 hoặc trong (0; 1)
    S = sorted(random.sample(range(2, 12), 4))
    mn, mx = S[0], S[-1]
    T = random.choice([10, 12, 14])
    m_cert = T - mn + 1
    m_imp = T - mx
    rand_ms = list(range(m_imp + 1, m_cert))
    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$. Xét biến cố $E$: "$x + m > %s$" với $m$ là số nguyên.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tìm điều kiện của $m$ để $P(E) = 1$.\n'
                     '\\item Tìm điều kiện của $m$ để $P(E) = 0$.\n'
                     '\\item Liệt kê tất cả các giá trị nguyên của $m$ sao cho $0 < P(E) < 1$ và kiểm chứng tại một giá trị $m$ cụ thể trong đó.\n'
                     '\\end{enumEX}' % (fmt_set(S), T))

    m_sample = rand_ms[0]
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Để $P(E) = 1$, $E$ phải là biến cố chắc chắn, tức mọi $x \\in S$ đều thoả $x + m > %s \\Leftrightarrow %s + m > %s \\Leftrightarrow m > %s$. Vì $m \\in \\mathbb{Z}$ nên $m \\ge %s$.\n'
               '\\item Để $P(E) = 0$, $E$ phải là biến cố không thể, tức $%s + m \\le %s \\Leftrightarrow m \\le %s$.\n'
               '\\item Để $0 < P(E) < 1$, $E$ là biến cố ngẫu nhiên, tức là $%s < m < %s$, suy ra $m \\in %s$.\\\\\n'
               'Kiểm chứng với $m = %s$: khi $x = %s$ thì $%s + (%s) = %s \\le %s$ ($E$ không xảy ra), còn khi $x = %s$ thì $%s + (%s) = %s > %s$ ($E$ xảy ra).\n'
               '\\end{enumEX}'
               % (T, mn, T, T - mn, m_cert, mx, T, m_imp, m_imp, m_cert, fmt_set(rand_ms),
                  m_sample, mn, mn, m_sample, mn + m_sample, T, mx, mx, m_sample, mx + m_sample, T))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
