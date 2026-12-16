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

def bt_dang7_p4_b2_c8_ds7(self):
    # Dạng 7: Tìm P(A) và P(B) khi biết luôn xảy ra duy nhất A hoặc B và P(A) gấp k lần P(B)
    k = random.choice([3, 4, 9])
    pb_frac = frac(1, k + 1)
    pa_frac = frac(k, k + 1)
    pb_dec = Decimal(1) / Decimal(k + 1)
    pa_dec = Decimal(k) / Decimal(k + 1)
    pb_pct = fmt_num(pb_dec * 100)
    pa_pct = fmt_num(pa_dec * 100)
    noidungcauhoi = ('Một thí nghiệm luôn xảy ra duy nhất một trong hai biến cố $A$ hoặc $B$. Biết xác suất của biến cố $A$ gấp $%s$ lần xác suất của biến cố $B$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính xác suất của biến cố $A$ và biến cố $B$ (viết kết quả dưới cả ba dạng: phân số, số thập phân và phần trăm).\n'
                     '\\item Giải thích vì sao hai biến cố $A$ và $B$ không đồng khả năng.\n'
                     '\\end{enumEX}' % k)

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì luôn xảy ra duy nhất một trong hai biến cố $A$ hoặc $B$ nên $P(A) + P(B) = 1$.\\\\\n'
               'Mà $P(A) = %s \\cdot P(B)$ nên ta có: $%s \\cdot P(B) + P(B) = 1 \\Leftrightarrow %s \\cdot P(B) = 1 \\Rightarrow P(B) = %s = %s = %s\\%%$.\\\\\n'
               'Từ đó $P(A) = 1 - %s = %s = %s = %s\\%%$.\n'
               '\\item Hai biến cố $A$ và $B$ không đồng khả năng vì $P(A) = %s \\neq P(B) = %s$ (khả năng xảy ra của $A$ lớn gấp $%s$ lần khả năng xảy ra của $B$).\n'
               '\\end{enumEX}'
               % (k, k, k + 1, fmt_num(pb_frac), fmt_num(pb_dec), pb_pct,
                  fmt_num(pb_frac), fmt_num(pa_frac), fmt_num(pa_dec), pa_pct,
                  fmt_num(pa_frac), fmt_num(pb_frac), k))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
