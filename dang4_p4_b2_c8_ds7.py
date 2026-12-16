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

def bt_dang4_p4_b2_c8_ds7(self):
    # Dạng 4: Chọn một số từ bốn số tự nhiên liên tiếp (mô hình Bài 8.11)
    a = random.choice([10, 12, 20, 22])
    S = [a, a + 1, a + 2, a + 3]
    div5 = [v for v in S if v % 5 == 0][0]
    p_no = 7 if all(v % 7 != 0 for v in S) else 11
    evens = [v for v in S if v % 2 == 0]
    odds = [v for v in S if v % 2 == 1]
    noidungcauhoi = ('Chọn ngẫu nhiên một số trong bốn số $%s; %s; %s; %s$. Tìm xác suất của các biến cố sau và giải thích rõ ràng:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item $A$: "Chọn được số chia hết cho $5$".\n'
                     '\\item $B$: "Chọn được số có hai chữ số".\n'
                     '\\item $C$: "Chọn được số chia hết cho $%s$".\n'
                     '\\item $D$: "Chọn được số lẻ".\n'
                     '\\end{enumEX}' % (S[0], S[1], S[2], S[3], p_no))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Bốn số $%s; %s; %s; %s$ có khả năng được chọn như nhau (đồng khả năng). Trong đó chỉ có duy nhất số $%s$ chia hết cho $5$, do đó xác suất của biến cố $A$ là $P(A) = \\dfrac{1}{4}$.\n'
               '\\item Cả $4$ số đã cho đều là số có hai chữ số nên $B$ là biến cố chắc chắn, suy ra $P(B) = 1$.\n'
               '\\item Không có số nào trong $4$ số trên chia hết cho $%s$ nên $C$ là biến cố không thể, suy ra $P(C) = 0$.\n'
               '\\item Trong $4$ số có đúng $2$ số lẻ (%s) và $2$ số chẵn (%s) nên hai biến cố "Số lẻ" và "Số chẵn" đồng khả năng và luôn xảy ra duy nhất một biến cố. Vậy $P(D) = \\dfrac{1}{2}$.\n'
               '\\end{enumEX}' % (S[0], S[1], S[2], S[3], div5, p_no, fmt_set(odds), fmt_set(evens)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
