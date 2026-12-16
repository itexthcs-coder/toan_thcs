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

def bt_dang13_p4_b2_c8_ds7(self):
    # Dạng 13: Lập số tự nhiên có hai chữ số khác nhau từ 3 chữ số -> phân tích nhóm đồng khả năng
    D = random.choice([[1, 2, 5], [2, 3, 7], [1, 4, 8]])
    nums = sorted([10 * a + b for a in D for b in D if a != b])
    odd_d = sum(1 for v in D if v % 2 == 1)
    even_d = 3 - odd_d
    noidungcauhoi = ('Từ ba chữ số thuộc tập hợp $D = %s$, lập ngẫu nhiên một số tự nhiên có hai chữ số khác nhau.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Liệt kê tất cả các số lập được và tìm xác suất để lập được số $%s$.\n'
                     '\\item Chứng minh ba biến cố "Số lập được có chữ số hàng chục là $%s$; là $%s$; là $%s$" là đồng khả năng và tìm xác suất của mỗi biến cố.\n'
                     '\\item Hai biến cố "Số lập được là số chẵn" và "Số lập được là số lẻ" có đồng khả năng không? Vì sao?\n'
                     '\\end{enumEX}' % (fmt_set(D), nums[0], D[0], D[1], D[2]))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Các số có hai chữ số khác nhau lập được gồm $6$ số đồng khả năng: $%s$. Vậy xác suất lập được số $%s$ là $\\dfrac{1}{6}$.\n'
               '\\item Mỗi chữ số trong $D$ đứng ở hàng chục đúng $2$ lần (ứng với $2$ trong $6$ số đồng khả năng) nên $3$ biến cố theo chữ số hàng chục là đồng khả năng và luôn xảy ra duy nhất một trong chúng. Vậy xác suất của mỗi biến cố bằng $\\dfrac{1}{3}$.\n'
               '\\item Không đồng khả năng. Giải thích: trong $D$ có $%s$ chữ số chẵn và $%s$ chữ số lẻ (khác nhau). Mỗi chữ số đứng ở hàng đơn vị $2$ lần nên có $%s$ số chẵn và $%s$ số lẻ (số lượng không bằng nhau).\n'
               '\\end{enumEX}' % (fmt_set(nums), nums[0], even_d, odd_d, 2 * even_d, 2 * odd_d))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
