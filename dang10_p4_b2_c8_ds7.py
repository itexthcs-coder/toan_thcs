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

def bt_dang10_p4_b2_c8_ds7(self):
    # Dạng 10: Chia 12 tấm thẻ thành 4 nhóm bằng nhau và gộp nhóm thành 2 biến cố đồng khả năng
    n = 12
    noidungcauhoi = ('Một hộp chứa $12$ tấm thẻ giống nhau đánh số từ $1$ đến $12$. Rút ngẫu nhiên một tấm thẻ và phân loại vào $4$ nhóm:\\\\\n'
                     '- Nhóm $1$: các số $1; 2; 3$; \\quad Nhóm $2$: các số $4; 5; 6$;\\\\\n'
                     '- Nhóm $3$: các số $7; 8; 9$; \\quad Nhóm $4$: các số $10; 11; 12$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Chứng minh $4$ biến cố rơi vào Nhóm $1; 2; 3; 4$ là đồng khả năng và tìm xác suất của mỗi biến cố.\n'
                     '\\item Xét biến cố $E$: "Rút được thẻ thuộc Nhóm $1$ hoặc Nhóm $2$" và biến cố $F$: "Rút được thẻ thuộc Nhóm $3$ hoặc Nhóm $4$". Tìm xác suất của $E$ và $F$.\n'
                     '\\end{enumEX}')

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Cả $12$ tấm thẻ đều đồng khả năng, trong khi mỗi nhóm đều gồm đúng $3$ tấm thẻ nên khả năng rút được thẻ thuộc mỗi nhóm là như nhau ($4$ biến cố đồng khả năng). Mặt khác mỗi lần rút luôn rơi vào duy nhất một trong $4$ nhóm, nên xác suất rơi vào mỗi nhóm bằng $\\dfrac{1}{4}$.\n'
               '\\item Biến cố $E$ gồm $6$ tấm thẻ ($1$ đến $6$) và biến cố $F$ cũng gồm $6$ tấm thẻ ($7$ đến $12$), nên $E$ và $F$ đồng khả năng. Vì luôn xảy ra duy nhất $E$ hoặc $F$ nên $P(E) = P(F) = \\dfrac{1}{2}$.\n'
               '\\end{enumEX}')

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
