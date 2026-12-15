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

def bt_dang10_p4_b1_c8_ds7(self):
    # Dạng 10: Lập số tự nhiên có hai chữ số khác nhau từ 3 chữ số cho trước
    D = random.choice([[1, 2, 5], [2, 3, 6], [1, 4, 7]])
    nums = [10 * a + b for a in D for b in D if a != b]
    div3 = [v for v in nums if v % 3 == 0]
    non_div3 = [v for v in nums if v % 3 != 0]
    primes = [v for v in nums if is_prime(v)]
    non_primes = [v for v in nums if not is_prime(v)]
    noidungcauhoi = ('Từ $3$ chữ số trong tập hợp $D = %s$, lập ngẫu nhiên một số tự nhiên có hai chữ số khác nhau.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Viết tập hợp $M$ gồm tất cả các số có thể lập được.\n'
                     '\\item Phân loại và giải thích các biến cố: $A$: "Số lập được lớn hơn $10$"; $B$: "Số lập được chia hết cho $3$"; $C$: "Số lập được là số nguyên tố".\n'
                     '\\end{enumEX}' % fmt_set(D))

    t_b = classify_ev([v % 3 == 0 for v in nums])
    b_desc = ('vì có số chia hết cho $3$ là $%s$ và số không chia hết cho $3$ là $%s$' % (div3[0], non_div3[0])) if div3 else ('vì tổng hai chữ số bất kỳ lấy từ $D$ đều không chia hết cho $3$')
    t_c = classify_ev([is_prime(v) for v in nums])
    c_desc = ('vì có số nguyên tố là $%s$ và hợp số là $%s$' % (primes[0], non_primes[0])) if primes else ('vì mọi số trong $M$ đều là hợp số')
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Các số tự nhiên có hai chữ số khác nhau lập được gồm $%s$ số: $M = %s$.\n'
               '\\item Phân loại các biến cố trên tập $M$:\\\\\n'
               '- $A$ là biến cố chắc chắn vì số nhỏ nhất trong $M$ là $%s > 10$.\\\\\n'
               '- $B$ là %s %s.\\\\\n'
               '- $C$ là %s %s.\n'
               '\\end{enumEX}' % (len(nums), fmt_set(nums), min(nums), t_b, b_desc, t_c, c_desc))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
