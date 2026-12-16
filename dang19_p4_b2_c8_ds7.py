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

def bt_dang19_p4_b2_c8_ds7(self):
    # Dạng 19 (Ứng dụng thực tế): Phân tích xác suất thắng, hòa, thua của trận đấu bóng đá
    win_a = random.choice([55, 60, 65])
    draw = random.choice([10, 15, 20])
    lose_a = 100 - win_a - draw
    noidungcauhoi = ('Trước trận đấu bóng đá giữa hai đội $A$ và $B$, các chuyên gia nhận định xác suất thắng của đội $A$ là $%s\\%%$, xác suất hai đội hoà là $%s\\%%$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tính xác suất thắng của đội $B$ và cho biết đội nào có khả năng thắng cao hơn.\n'
                     '\\item Trong một trận đấu giao hữu khác theo thể thức loại trực tiếp (không có tỉ số hoà, chỉ thắng hoặc thua), giả sử xác suất thắng của đội $A$ gấp $3$ lần xác suất thắng của đội $B$. Tính xác suất thắng của mỗi đội dưới dạng phần trăm.\n'
                     '\\end{enumEX}' % (win_a, draw))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Đội $B$ thắng khi và chỉ khi đội $A$ thua. Vì tổng xác suất của ba kết quả thắng, hoà, thua của đội $A$ bằng $100\\%%$ nên xác suất thắng của đội $B$ là:\\\\\n'
               '$100\\%% - %s\\%% - %s\\%% = %s\\%%$.\\\\\n'
               'Vì $%s\\%% > %s\\%%$ nên đội $A$ có khả năng thắng cao hơn đội $B$.\n'
               '\\item Vì không có kết quả hoà nên $P(\\text{A thắng}) + P(\\text{B thắng}) = 100\\%%$.\\\\\n'
               'Mà $P(\\text{A thắng}) = 3 \\cdot P(\\text{B thắng})$ nên $4 \\cdot P(\\text{B thắng}) = 100\\%% \\Rightarrow P(\\text{B thắng}) = 25\\%%$ và $P(\\text{A thắng}) = 75\\%%$.\n'
               '\\end{enumEX}' % (win_a, draw, lose_a, win_a, lose_a))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
