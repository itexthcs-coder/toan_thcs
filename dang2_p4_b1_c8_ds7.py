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

def bt_dang2_p4_b1_c8_ds7(self):
    # Dạng 2: Phân tích tổng và tích số chấm khi gieo hai con xúc xắc cân đối 6 mặt
    s_target = random.choice([5, 6, 7, 8])
    p_prime = random.choice([7, 11, 13])
    faces = [1, 2, 3, 4, 5, 6]
    good_pairs = [(a, b) for a in faces for b in faces if a + b == s_target]
    pairs_tex = '; '.join('(%s; %s)' % (a, b) for a, b in good_pairs)
    noidungcauhoi = ('Gieo đồng thời hai con xúc xắc cân đối $6$ mặt (mỗi mặt ghi một số chấm từ $1$ đến $6$).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Giải thích vì sao biến cố $M$: "Tổng số chấm xuất hiện trên hai con xúc xắc lớn hơn $1$ và nhỏ hơn $13$" là biến cố chắc chắn.\n'
                     '\\item Liệt kê tất cả các kết quả thuận lợi của biến cố $N$: "Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%s$", từ đó cho biết $N$ thuộc loại biến cố nào.\n'
                     '\\item Biến cố $P$: "Tích số chấm xuất hiện trên hai con xúc xắc bằng $%s$" là loại biến cố nào? Giải thích.\n'
                     '\\end{enumEX}' % (s_target, p_prime))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì mỗi con xúc xắc có số chấm từ $1$ đến $6$ nên tổng số chấm nhỏ nhất là $1 + 1 = 2 > 1$ và lớn nhất là $6 + 6 = 12 < 13$. Do đó biến cố $M$ luôn xảy ra với mọi lần gieo, vậy $M$ là biến cố chắc chắn.\n'
               '\\item Các cặp kết quả $(a; b)$ làm tổng $a + b = %s$ gồm: $\\{%s\\}$ (có $%s$ kết quả thuận lợi).\\\\\n'
               'Vì còn nhiều cặp khác (chẳng hạn $(1; 1)$ có tổng bằng $2 \\neq %s$) làm $N$ không xảy ra nên $N$ là biến cố ngẫu nhiên.\n'
               '\\item Biến cố $P$ là biến cố không thể. Giải thích: Số $%s$ là số nguyên tố lớn hơn $6$, chỉ phân tích được thành $1 \\cdot %s$, nhưng không có mặt xúc xắc nào có $%s$ chấm nên tích số chấm không bao giờ bằng $%s$.\n'
               '\\end{enumEX}' % (s_target, pairs_tex, len(good_pairs), s_target, p_prime, p_prime, p_prime, p_prime))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
