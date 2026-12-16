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

def bt_dang2_p4_b2_c8_ds7(self):
    # Dạng 2: Gieo một con xúc xắc cân đối - giải thích đồng khả năng và tính xác suất
    m = random.choice([1, 2, 3, 4, 5, 6])
    noidungcauhoi = ('Gieo một con xúc xắc cân đối và đồng chất ($6$ mặt từ $1$ đến $6$ chấm).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Giải thích vì sao xác suất để số chấm xuất hiện là $%s$ bằng $\\dfrac{1}{6}$.\n'
                     '\\item Tính xác suất của biến cố $A$: "Số chấm xuất hiện nhỏ hơn $7$" và biến cố $B$: "Số chấm xuất hiện bằng $0$".\n'
                     '\\item Chứng minh hai biến cố "Số chấm là số chẵn" và "Số chấm là số lẻ" đồng khả năng và tính xác suất của mỗi biến cố.\n'
                     '\\end{enumEX}' % m)

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Do con xúc xắc cân đối nên $6$ biến cố "Số chấm xuất hiện bằng $1$", ..., "Số chấm xuất hiện bằng $6$" là đồng khả năng. Mặt khác, mỗi lần gieo luôn xảy ra duy nhất một trong $6$ biến cố này nên xác suất của mỗi biến cố đều bằng $\\dfrac{1}{6}$. Vậy xác suất ra mặt $%s$ chấm bằng $\\dfrac{1}{6}$.\n'
               '\\item Vì mọi mặt đều có từ $1$ đến $6$ chấm nên $A$ là biến cố chắc chắn ($P(A) = 1$), còn $B$ là biến cố không thể ($P(B) = 0$).\n'
               '\\item Trên con xúc xắc có $3$ mặt chẵn ($2; 4; 6$) và $3$ mặt lẻ ($1; 3; 5$) có số lượng bằng nhau nên hai biến cố "Số chấm chẵn" và "Số chấm lẻ" là đồng khả năng. Vì luôn xảy ra duy nhất một trong hai biến cố này nên xác suất mỗi biến cố bằng $\\dfrac{1}{2}$.\n'
               '\\end{enumEX}' % m)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
