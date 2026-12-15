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

def bt_dang3_p4_b1_c8_ds7(self):
    # Dạng 3: Bảng phân loại 4 biến cố khi rút ngẫu nhiên mỗi hộp 1 tấm thẻ (mô hình Bài 8.2)
    n = random.choice([5, 6, 7])
    k = random.choice([2, 3])
    s_sum = n + 1
    noidungcauhoi = ('Có hai chiếc hộp kín, mỗi hộp đựng $%s$ tấm thẻ ghi các số $1; 2; \\dots; %s$. Rút ngẫu nhiên một tấm thẻ từ mỗi hộp.\n'
                     'Hãy hoàn thành bảng phân loại các biến cố dưới đây và giải thích lý do cho từng trường hợp:\n'
                     '\\begin{center}\n'
                     '\\begin{tabular}{|l|c|}\n'
                     '\\hline\n'
                     '\\textbf{Biến cố} & \\textbf{Loại biến cố} \\\\\n'
                     '\\hline\n'
                     '$A$: Chênh lệch giữa hai số ghi trên hai tấm thẻ bé hơn $%s$ & ? \\\\\n'
                     '\\hline\n'
                     '$B$: Tổng các số ghi trên hai tấm thẻ bằng $%s$ & ? \\\\\n'
                     '\\hline\n'
                     '$C$: Tổng các số ghi trên hai tấm thẻ lớn hơn $1$ & ? \\\\\n'
                     '\\hline\n'
                     '$D$: Chênh lệch giữa hai số ghi trên hai tấm thẻ bằng $%s$ & ? \\\\\n'
                     '\\hline\n'
                     '\\end{tabular}\n'
                     '\\end{center}' % (n, n, k, s_sum, n))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Biến cố $A$ là \\textbf{biến cố ngẫu nhiên}: nếu rút được $(1; 1)$ thì chênh lệch là $0 < %s$ ($A$ xảy ra); nếu rút được $(1; %s)$ thì chênh lệch là $%s \\ge %s$ ($A$ không xảy ra).\n'
               '\\item Biến cố $B$ là \\textbf{biến cố ngẫu nhiên}: nếu rút được $(1; %s)$ thì tổng bằng $%s$ ($B$ xảy ra); nếu rút được $(1; 1)$ thì tổng bằng $2 \\neq %s$ ($B$ không xảy ra).\n'
               '\\item Biến cố $C$ là \\textbf{biến cố chắc chắn}: tổng nhỏ nhất có thể là $1 + 1 = 2 > 1$ nên biến cố $C$ luôn xảy ra.\n'
               '\\item Biến cố $D$ là \\textbf{biến cố không thể}: chênh lệch lớn nhất có thể giữa hai số từ $1$ đến $%s$ là $%s - 1 = %s < %s$ nên không bao giờ bằng $%s$.\n'
               '\\end{enumEX}' % (k, n, n - 1, k, n, s_sum, s_sum, n, n, n - 1, n, n))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
