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

def bt_dang6_p4_b1_c8_ds7(self):
    # Dạng 6: Biến cố về lũy thừa và giá trị tuyệt đối trên tập hợp số nguyên có cả âm, 0 và dương
    a = random.choice([2, 3])
    b = random.choice([4, 5])
    S = [-b, -a, 0, a, b]
    noidungcauhoi = ('Chọn ngẫu nhiên một số nguyên $x$ từ tập hợp $S = %s$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Phân loại và giải thích các biến cố sau: $A$: "$x^2 \\ge 0$"; $B$: "$x^3 < 0$"; $C$: "$|x| > %s$".\n'
                     '\\item Cần loại bỏ phần tử nào khỏi $S$ để biến cố $D$: "$x^2 > 0$" trở thành biến cố chắc chắn?\n'
                     '\\end{enumEX}' % (fmt_set(S), b))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Phân loại từng biến cố:\\\\\n'
               '- $A$ là biến cố chắc chắn vì bình phương của mọi số thực đều không âm ($x^2 \\ge 0$ với mọi $x \\in S$).\\\\\n'
               '- $B$ là biến cố ngẫu nhiên vì khi $x = -%s$ thì $(- %s)^3 = %s < 0$ ($B$ xảy ra), còn khi $x = %s$ thì $%s^3 = %s > 0$ ($B$ không xảy ra).\\\\\n'
               '- $C$ là biến cố không thể vì giá trị tuyệt đối lớn nhất trong $S$ là $|\\pm %s| = %s$, không có phần tử nào có $|x| > %s$.\n'
               '\\item Trong $S = %s$, chỉ có $x = 0$ làm $x^2 = 0$ (vi phạm $x^2 > 0$), còn mọi phần tử khác $0$ đều có $x^2 > 0$. Vậy cần loại bỏ đúng phần tử $0$ khỏi $S$.\n'
               '\\end{enumEX}' % (a, a, (-a) ** 3, a, a, a ** 3, b, b, b, fmt_set(S)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
