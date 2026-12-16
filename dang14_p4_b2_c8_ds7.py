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

def bt_dang14_p4_b2_c8_ds7(self):
    # Dạng 14: Phân tích lập luận đúng/sai về điều kiện áp dụng công thức 1/2 (đồng khả năng vs xung khắc)
    n_even = random.choice([4, 6])
    n_odd = random.choice([2, 3])
    noidungcauhoi = ('Một hộp có $%s$ thẻ ghi số chẵn và $%s$ thẻ ghi số lẻ. Bạn An rút ngẫu nhiên một thẻ và phát biểu: "Vì chỉ xảy ra hoặc biến cố $A$ (rút thẻ chẵn) hoặc biến cố $B$ (rút thẻ lẻ) nên xác suất của mỗi biến cố $A$ và $B$ đều bằng $\\dfrac{1}{2}$." Bạn Bình cho rằng lập luận đó sai.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Theo em, bạn nào nói đúng? Giải thích sai sót trong lập luận của bạn An.\n'
                     '\\item Cần thay đổi số lượng thẻ trong hộp như thế nào để khẳng định "$P(A) = P(B) = \\dfrac{1}{2}$" trở thành đúng?\n'
                     '\\end{enumEX}' % (n_even, n_odd))

    diff = n_even - n_odd
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Bạn \\textbf{Bình nói đúng}, bạn An nói sai.\\\\\n'
               'Giải thích: Quy tắc xác suất bằng $\\dfrac{1}{2}$ chỉ áp dụng được khi hai biến cố $A$ và $B$ vừa luôn xảy ra duy nhất một biến cố, vừa phải \\textbf{đồng khả năng}. Trong hộp có $%s$ thẻ chẵn nhưng chỉ có $%s$ thẻ lẻ nên khả năng rút được thẻ chẵn lớn hơn khả năng rút được thẻ lẻ ($A$ và $B$ không đồng khả năng), do đó $P(A) \\neq P(B) \\neq \\dfrac{1}{2}$.\n'
               '\\item Cần thêm $%s$ thẻ ghi số lẻ (hoặc bớt đi $%s$ thẻ ghi số chẵn) để số thẻ chẵn và số thẻ lẻ trong hộp bằng nhau, khi đó $A$ và $B$ đồng khả năng và có xác suất cùng bằng $\\dfrac{1}{2}$.\n'
               '\\end{enumEX}' % (n_even, n_odd, diff, diff))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
