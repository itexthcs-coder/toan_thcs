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

def bt_dang5_p4_b2_c8_ds7(self):
    # Dạng 5: Gieo đồng thời hai đồng xu cân đối - phân tích 4 kết quả đồng khả năng
    face_a, code_a = random.choice([('Sấp', 'SS'), ('Ngửa', 'NN')])

    pair_b = random.choice([
        ('Hai đồng xu xuất hiện hai mặt giống nhau', 'SS', 'NN',
         'Hai đồng xu xuất hiện một Sấp, một Ngửa', 'SN', 'NS'),
        ('Đồng xu thứ nhất ra mặt Sấp', 'SS', 'SN',
         'Đồng xu thứ nhất ra mặt Ngửa', 'NS', 'NN'),
        ('Đồng xu thứ hai ra mặt Sấp', 'SS', 'NS',
         'Đồng xu thứ hai ra mặt Ngửa', 'SN', 'NN'),
    ])
    ev_a_name, a1, a2, ev_b_name, b1, b2 = pair_b

    ev_c_opts = [
        ('Có không quá $2$ mặt Ngửa xuất hiện',
         'Khi gieo $2$ đồng xu, số mặt Ngửa nhiều nhất chỉ là $2$ (luôn không quá $2$), nên $C$ là biến cố chắc chắn và $P(C) = 1$.'),
        ('Có nhiều hơn $2$ mặt Sấp xuất hiện',
         'Khi gieo $2$ đồng xu, số mặt Sấp nhiều nhất là $2$ (không thể nhiều hơn $2$), nên $C$ là biến cố không thể và $P(C) = 0$.'),
        ('Có ít nhất $1$ mặt Ngửa xuất hiện',
         'Biến cố $C$ xảy ra khi gặp một trong $3$ kết quả đồng khả năng là $SN; NS; NN$. Vậy $P(C) = \\dfrac{3}{4}$.'),
        ('Có đúng $1$ mặt Sấp xuất hiện',
         'Biến cố $C$ xảy ra khi gặp một trong $2$ kết quả đồng khả năng là $SN$ hoặc $NS$. Vậy $P(C) = \\dfrac{2}{4} = \\dfrac{1}{2}$.'),
    ]
    ev_c_name, ev_c_sol = random.choice(ev_c_opts)

    noidungcauhoi = (
        'Gieo đồng thời hai đồng xu cân đối và đồng chất (kí hiệu mặt Sấp là $S$, mặt Ngửa là $N$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê $4$ kết quả có thể dưới dạng chữ cái và giải thích vì sao xác suất của biến cố ``Cả hai đồng xu đều ra mặt %s\'\' bằng $\\dfrac{1}{4}$.\n'
        '\\item Chứng minh hai biến cố $A$: ``%s\'\' và $B$: ``%s\'\' là đồng khả năng, từ đó tìm xác suất của $A$ và $B$.\n'
        '\\item Tìm xác suất của biến cố $C$: ``%s\'\'.\n'
        '\\end{enumEX}'
        % (face_a, ev_a_name, ev_b_name, ev_c_name)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bốn kết quả có thể là $SS; SN; NS; NN$. Vì hai đồng xu đều cân đối nên $4$ kết quả này đồng khả năng và mỗi lần gieo luôn xảy ra duy nhất một kết quả. Do đó xác suất của biến cố $%s$ (cả hai mặt đều %s) là $\\dfrac{1}{4}$.\n'
        '\\item Biến cố $A$ xảy ra khi gặp một trong $2$ kết quả đồng khả năng là $%s$ hoặc $%s$. Biến cố $B$ xảy ra khi gặp một trong $2$ kết quả đồng khả năng là $%s$ hoặc $%s$. Vì cùng gồm $2$ kết quả đồng khả năng nên $A$ và $B$ đồng khả năng. Mặt khác luôn xảy ra duy nhất $A$ hoặc $B$ nên $P(A) = P(B) = \\dfrac{1}{2}$.\n'
        '\\item %s\n'
        '\\end{enumEX}'
        % (code_a, face_a, a1, a2, b1, b2, ev_c_sol)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
