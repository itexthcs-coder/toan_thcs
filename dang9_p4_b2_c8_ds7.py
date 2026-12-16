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

def bt_dang9_p4_b2_c8_ds7(self):
    # Dạng 9: Tập số nguyên gồm âm, 0 và dương - phân tích đồng khả năng và điều chỉnh tập
    n_pos = random.choice([2, 3])
    n_neg = n_pos + random.choice([1, 2])
    neg_vals = [-2 * i - 1 for i in range(n_neg)][::-1]
    pos_vals = [2 * i + 2 for i in range(n_pos)]
    S = neg_vals + [0] + pos_vals
    to_remove = [0] + neg_vals[:n_neg - n_pos]
    S_new = neg_vals[n_neg - n_pos:] + pos_vals
    noidungcauhoi = ('Cho tập hợp $S = %s$. Chọn ngẫu nhiên một số $x$ từ tập hợp $S$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Hai biến cố $A$: "$x > 0$" và $B$: "$x < 0$" có đồng khả năng không? Vì sao?\n'
                     '\\item Cần loại bỏ những phần tử nào khỏi $S$ để trên tập hợp mới nhận được, hai biến cố $A$ và $B$ là đồng khả năng và mỗi biến cố có xác suất đúng bằng $\\dfrac{1}{2}$?\n'
                     '\\item Trên tập $S$ ban đầu, tính xác suất của hai biến cố "$x^2 \\ge 0$" và "$x^2 < 0$".\n'
                     '\\end{enumEX}' % fmt_set(S))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Trong $S$ có $%s$ số âm và chỉ có $%s$ số dương nên khả năng chọn trúng số âm lớn hơn khả năng chọn trúng số dương. Vậy $A$ và $B$ không đồng khả năng.\n'
               '\\item Muốn $A$ và $B$ đồng khả năng và có xác suất $\\dfrac{1}{2}$ (tức luôn xảy ra duy nhất một trong hai biến cố $x > 0$ hoặc $x < 0$), tập hợp mới phải không còn số $0$ và phải có số lượng số âm bằng số lượng số dương ($%s$ số).\\\\\n'
               'Vậy cần loại bỏ $1$ số $0$ và $%s$ số âm (chẳng hạn loại bỏ các phần tử $%s$ để còn lại tập $%s$).\n'
               '\\item Vì bình phương mọi số luôn không âm nên "$x^2 \\ge 0$" là biến cố chắc chắn (xác suất bằng $1$), còn "$x^2 < 0$" là biến cố không thể (xác suất bằng $0$).\n'
               '\\end{enumEX}' % (n_neg, n_pos, n_pos, n_neg - n_pos, fmt_set(to_remove), fmt_set(S_new)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
