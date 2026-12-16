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

def bt_dang12_p4_b2_c8_ds7(self):
    # Dạng 12: Xác suất nghiệm của phương trình đại số khi chọn giá trị x từ tập hợp S
    n = random.choice([4, 5])
    a = random.choice([2, 3])
    r = random.choice([2, 3, 4])
    b = random.choice([-4, -1, 2, 5])
    c = a * r + b
    S = list(range(r - 1, r - 1 + n))
    k_pos = random.choice([1, 4, 9])
    eq_tex = '%sx %s = %s' % (a, ('+ %s' % b) if b > 0 else ('- %s' % abs(b)), c)
    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Giải phương trình $%s$, từ đó tính xác suất để số $x$ được chọn là nghiệm của phương trình đó.\n'
                     '\\item Tính xác suất để số $x$ được chọn thoả mãn $x^2 + %s = 0$ và giải thích.\n'
                     '\\end{enumEX}' % (fmt_set(S), eq_tex, k_pos))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Ta có $%s \\Leftrightarrow %sx = %s \\Leftrightarrow x = %s$.\\\\\n'
               'Trong $%s$ phần tử đồng khả năng của tập $S = %s$, chỉ có duy nhất một phần tử là nghiệm $x = %s$. Vậy xác suất bằng $\\dfrac{1}{%s}$.\n'
               '\\item Vì $x^2 \\ge 0$ với mọi $x$ nên $x^2 + %s \\ge %s > 0$, phương trình $x^2 + %s = 0$ vô nghiệm. Do đó biến cố đã cho là biến cố không thể, xác suất bằng $0$.\n'
               '\\end{enumEX}' % (eq_tex, a, c - b, r, n, fmt_set(S), r, n, k_pos, k_pos, k_pos))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
