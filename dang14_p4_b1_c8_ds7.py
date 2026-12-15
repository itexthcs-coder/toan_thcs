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

def bt_dang14_p4_b1_c8_ds7(self):
    # Dạng 14: Phép thử chọn số từ bảng số 2x3 và kiểm tra tính chia hết cho 2, 3, 6
    grid = random.choice([
        [[6, 12, 18], [24, 30, 36]],
        [[2, 4, 8], [10, 14, 16]],
    ])
    flat = grid[0] + grid[1]
    t6 = classify_ev([v % 6 == 0 for v in flat])
    t3 = classify_ev([v % 3 == 0 for v in flat])
    noidungcauhoi = ('Cho bảng gồm $6$ ô số như sau:\n'
                     '\\begin{center}\n'
                     '\\begin{tabular}{|c|c|c|}\n'
                     '\\hline\n'
                     '$%s$ & $%s$ & $%s$ \\\\\n'
                     '\\hline\n'
                     '$%s$ & $%s$ & $%s$ \\\\\n'
                     '\\hline\n'
                     '\\end{tabular}\n'
                     '\\end{center}\n'
                     'Chọn ngẫu nhiên một số từ bảng trên.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Phân loại biến cố $A$: "Số được chọn chia hết cho $2$" và biến cố $B$: "Số được chọn chia hết cho $3$".\n'
                     '\\item Từ kết quả câu a), cho biết biến cố $C$: "Số được chọn chia hết cho $6$" là loại biến cố nào? Giải thích.\n'
                     '\\end{enumEX}' % tuple(flat))

    if t6 == 'biến cố chắc chắn':
        msg_b = 'Cả $6$ số trong bảng đều là bội của $3$ nên $B$ là biến cố chắc chắn'
        msg_c = 'Vì mọi số trong bảng đều vừa chia hết cho $2$ vừa chia hết cho $3$, mà $\\text{ƯCLN}(2, 3) = 1$ nên mọi số đều chia hết cho $6$. Vậy $C$ là biến cố chắc chắn.'
    else:
        msg_b = 'Trong bảng không có số nào chia hết cho $3$ nên $B$ là biến cố không thể'
        msg_c = 'Một số chia hết cho $6$ thì phải chia hết cho $3$. Vì không có số nào chia hết cho $3$ nên không có số nào chia hết cho $6$. Vậy $C$ là biến cố không thể.'
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Mọi số trong bảng đều là số chẵn nên biến cố $A$ là biến cố chắc chắn. %s.\n'
               '\\item %s\n'
               '\\end{enumEX}' % (msg_b, msg_c))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
