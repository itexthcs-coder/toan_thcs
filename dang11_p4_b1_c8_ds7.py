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

def bt_dang11_p4_b1_c8_ds7(self):
    # Dạng 11: Phân tích lập luận đúng/sai về định nghĩa biến cố và nêu ví dụ
    d = random.choice([3, 4, 5])
    S = [d, 2 * d, 2 * d + 1, 3 * d]
    noidungcauhoi = ('Khi xét phép thử "Chọn ngẫu nhiên một số từ tập hợp $S = %s$" và biến cố $A$: "Số được chọn chia hết cho $%s$", hai bạn Minh và Lan tranh luận như sau:\\\\\n'
                     '- Bạn Minh: "Vì $%s$ chia hết cho $%s$ và có thể rút trúng $%s$ nên $A$ là biến cố chắc chắn."\\\\\n'
                     '- Bạn Lan: "Không đúng! $A$ chỉ là biến cố ngẫu nhiên vì trong $S$ vẫn còn số không chia hết cho $%s$."\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Theo em, bạn nào nói đúng? Hãy giải thích chi tiết dựa vào định nghĩa các loại biến cố.\n'
                     '\\item Cần bỏ bớt phần tử nào khỏi $S$ để khẳng định của bạn Minh trở thành đúng?\n'
                     '\\end{enumEX}' % (fmt_set(S), d, d, d, d, d))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Bạn \\textbf{Lan nói đúng}, bạn Minh nói sai.\\\\\n'
               'Giải thích: Biến cố chắc chắn là biến cố biết trước được \\textit{luôn} xảy ra ở mọi kết quả có thể. Trong tập $S = %s$, nếu chọn trúng $%s$ thì $A$ xảy ra, nhưng nếu chọn trúng $%s$ (không chia hết cho $%s$) thì $A$ không xảy ra. Do không biết trước được $A$ có xảy ra hay không nên $A$ là biến cố ngẫu nhiên.\n'
               '\\item Cần bỏ bớt phần tử $%s$ khỏi tập hợp $S$ để mọi phần tử còn lại thuộc $\\{%s; %s; %s\\}$ đều chia hết cho $%s$, khi đó $A$ mới là biến cố chắc chắn.\n'
               '\\end{enumEX}' % (fmt_set(S), d, 2 * d + 1, d, 2 * d + 1, S[0], S[1], S[3], d))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
