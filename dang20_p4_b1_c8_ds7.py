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

def bt_dang20_p4_b1_c8_ds7(self):
    # Dạng 20 (Ứng dụng thực tế): Bốc thăm phiếu quà tặng siêu thị và bài toán trường hợp xấu nhất
    c50 = random.choice([8, 10, 12])
    c100 = random.choice([4, 5, 6])
    c200 = random.choice([2, 3])
    tot = c50 + c100 + c200
    k_min = c50 + c100 + 1
    noidungcauhoi = ('Một siêu thị chuẩn bị một hộp kín đựng phiếu mua hàng tri ân gồm $%s$ phiếu mệnh giá $50\\text{ nghìn đồng}$, $%s$ phiếu mệnh giá $100\\text{ nghìn đồng}$ và $%s$ phiếu mệnh giá $200\\text{ nghìn đồng}$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Nếu một khách hàng rút ngẫu nhiên $1$ phiếu, hãy phân loại và giải thích các biến cố sau:\\\\\n'
                     '- $A$: "Khách hàng rút được phiếu mệnh giá lớn hơn hoặc bằng $50\\text{ nghìn đồng}$";\\\\\n'
                     '- $B$: "Khách hàng rút được phiếu mệnh giá $200\\text{ nghìn đồng}$";\\\\\n'
                     '- $C$: "Khách hàng rút được phiếu mệnh giá $500\\text{ nghìn đồng}$".\n'
                     '\\item Giả sử siêu thị cho phép rút đồng thời $k$ phiếu (không hoàn lại). Cần lấy $k$ ít nhất bằng bao nhiêu để biến cố "Có ít nhất $1$ phiếu mệnh giá $200\\text{ nghìn đồng}$" là biến cố chắc chắn? Giải thích lập luận của em.\n'
                     '\\end{enumEX}' % (c50, c100, c200))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Khi rút $1$ phiếu từ hộp:\\\\\n'
               '- $A$ là biến cố chắc chắn vì mệnh giá nhỏ nhất trong hộp là $50\\text{ nghìn đồng}$.\\\\\n'
               '- $B$ là biến cố ngẫu nhiên vì trong hộp có $%s$ phiếu $200\\text{ nghìn đồng}$ (nếu rút trúng thì $B$ xảy ra) và $%s$ phiếu mệnh giá khác (nếu rút trúng thì $B$ không xảy ra).\\\\\n'
               '- $C$ là biến cố không thể vì trong hộp không có phiếu mệnh giá $500\\text{ nghìn đồng}$.\n'
               '\\item Tổng số phiếu không phải mệnh giá $200\\text{ nghìn đồng}$ là: $%s + %s = %s$ (phiếu).\\\\\n'
               'Trong trường hợp xấu nhất, người rút có thể lấy hết cả $%s$ phiếu $50\\text{ nghìn đồng}$ và $100\\text{ nghìn đồng}$ mà vẫn chưa có phiếu $200\\text{ nghìn đồng}$. Khi lấy thêm $1$ phiếu nữa, tức là $k = %s + 1 = %s$ phiếu, thì chắc chắn phải có ít nhất $1$ phiếu $200\\text{ nghìn đồng}$. Vậy cần lấy ít nhất $%s$ phiếu.\n'
               '\\end{enumEX}' % (c200, c50 + c100, c50, c100, c50 + c100, c50 + c100, c50 + c100, k_min, k_min))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
