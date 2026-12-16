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

def bt_dang8_p4_b2_c8_ds7(self):
    # Dạng 8: Tập hợp các ước nguyên dương của hợp số N = p * q (chứng minh đồng khả năng & tính xác suất)
    p, q = random.choice([(2, 3), (2, 5), (2, 7), (3, 5), (3, 7)])
    N = p * q
    U = [1, p, q, N]
    noidungcauhoi = ('Gọi $U$ là tập hợp các ước nguyên dương của số $%s$. Chọn ngẫu nhiên một phần tử $x \\in U$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Liệt kê tập hợp $U$ và tìm xác suất để chọn được đúng số $%s$.\n'
                     '\\item Chứng minh rằng hai biến cố $A$: "$x$ là số nguyên tố" và $B$: "$x$ không phải là số nguyên tố" là đồng khả năng, từ đó tìm xác suất của biến cố $A$.\n'
                     '\\item Nêu một biến cố gắn với phép thử trên có xác suất bằng $1$ và một biến cố có xác suất bằng $0$.\n'
                     '\\end{enumEX}' % (N, q))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Tập hợp các ước nguyên dương của $%s$ là $U = %s$ (gồm $4$ phần tử đồng khả năng). Vậy xác suất để chọn được số $%s$ là $\\dfrac{1}{4}$.\n'
               '\\item Trong tập $U = %s$, có đúng $2$ số nguyên tố là $%s; %s$ và $2$ số không phải số nguyên tố là $1; %s$. Vì số kết quả thuận lợi bằng nhau ($2 = 2$) nên $A$ và $B$ đồng khả năng. Mặt khác luôn xảy ra duy nhất $A$ hoặc $B$ nên $P(A) = P(B) = \\dfrac{1}{2}$.\n'
               '\\item Ví dụ biến cố có xác suất bằng $1$: "$%s$ chia hết cho $x$" (vì chắc chắn); biến cố có xác suất bằng $0$: "$x > %s$" (vì không thể).\n'
               '\\end{enumEX}' % (N, fmt_set(U), q, fmt_set(U), p, q, N, N, N))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
