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

def bt_dang6_p4_b2_c8_ds7(self):
    # Dạng 6: Hệ 3 biến cố xung khắc đầy đủ A, B, C với xác suất phân số và phần trăm
    p_a_frac, p_b_pct = random.choice([
        (frac(1, 4), 35),
        (frac(1, 5), 35),
        (frac(3, 20), 35),
        (frac(1, 4), 30),
    ])
    p_a_pct = int(p_a_frac * 100)
    p_c_pct = 100 - p_a_pct - p_b_pct
    p_c_frac = frac(p_c_pct, 100)
    noidungcauhoi = ('Trong một phép thử toán học luôn xảy ra duy nhất một trong ba biến cố $A, B, C$. Biết xác suất của biến cố $A$ là $%s$ và xác suất của biến cố $B$ là $%s\\%%$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính xác suất của biến cố $C$ (biểu diễn dưới cả hai dạng: phân số tối giản và phần trăm).\n'
                     '\\item Trong ba biến cố $A, B, C$, biến cố nào có nhiều khả năng xảy ra nhất, biến cố nào ít khả năng xảy ra nhất? Ba biến cố $A, B, C$ có đồng khả năng không? Vì sao?\n'
                     '\\end{enumEX}' % (fmt_num(p_a_frac), p_b_pct))

    order = sorted([('A', p_a_pct), ('B', p_b_pct), ('C', p_c_pct)], key=lambda it: it[1])
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Đổi $P(A) = %s = %s\\%%$.\\\\\n'
               'Vì phép thử luôn xảy ra duy nhất một trong ba biến cố $A, B, C$ nên tổng xác suất bằng $100\\%%$ (hay $1$).\\\\\n'
               'Suy ra $P(C) = 100\\%% - %s\\%% - %s\\%% = %s\\%% = %s$.\n'
               '\\item So sánh: $%s\\%% < %s\\%% < %s\\%%$, nên biến cố $%s$ nhiều khả năng xảy ra nhất và biến cố $%s$ ít khả năng xảy ra nhất.\\\\\n'
               'Ba biến cố $A, B, C$ không đồng khả năng vì xác suất xảy ra của chúng khác nhau ($P(A) = %s\\%% \\neq P(B) = %s\\%%$).\n'
               '\\end{enumEX}'
               % (fmt_num(p_a_frac), p_a_pct, p_a_pct, p_b_pct, p_c_pct, fmt_num(p_c_frac),
                  order[0][1], order[1][1], order[2][1], order[2][0], order[0][0], p_a_pct, p_b_pct))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
