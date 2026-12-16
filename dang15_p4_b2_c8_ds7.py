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

def bt_dang15_p4_b2_c8_ds7(self):
    # Dạng 15: Chọn ngẫu nhiên 2 số phân biệt từ tập S = {2n+1; 2n+2; 2n+3} -> xác suất tổng chẵn = 1/3
    k = random.choice([1, 3, 5])
    noidungcauhoi = ('Với mỗi số tự nhiên $n$, xét tập hợp gồm ba số nguyên liên tiếp $S = \\{2n + %s; 2n + %s; 2n + %s\\}$. Chọn ngẫu nhiên đồng thời hai số phân biệt $a, b$ từ tập hợp $S$.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Liệt kê $3$ cặp hai số $\\{a; b\\}$ có thể chọn được và tính tổng $a + b$ cho từng cặp.\n'
                     '\\item Chứng minh rằng với mọi $n \\in \\mathbb{N}$, xác suất của biến cố "Tổng $a + b$ là số chẵn" luôn bằng $\\dfrac{1}{3}$.\n'
                     '\\end{enumEX}' % (k, k + 1, k + 2))

    s1 = 2 * k + 1
    s2 = 2 * k + 2
    s3 = 2 * k + 3
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Ba cặp hai số phân biệt đồng khả năng là:\\\\\n'
               '- $E_1$: $\\{2n + %s; 2n + %s\\}$ có tổng $4n + %s$ (là số lẻ);\\\\\n'
               '- $E_2$: $\\{2n + %s; 2n + %s\\}$ có tổng $4n + %s$ (là số chẵn);\\\\\n'
               '- $E_3$: $\\{2n + %s; 2n + %s\\}$ có tổng $4n + %s$ (là số lẻ).\n'
               '\\item Vì $3$ cặp $E_1, E_2, E_3$ đồng khả năng và luôn xảy ra duy nhất một cặp nên xác suất chọn mỗi cặp bằng $\\dfrac{1}{3}$. Trong $3$ cặp chỉ có duy nhất cặp $E_2$ cho tổng $a + b = 4n + %s$ chẵn (vì cả $2n + %s$ và $2n + %s$ đều lẻ). Vậy xác suất của biến cố "Tổng $a + b$ là số chẵn" luôn bằng $\\dfrac{1}{3}$ với mọi $n \\in \\mathbb{N}$.\n'
               '\\end{enumEX}' % (k, k + 1, s1, k, k + 2, s2, k + 1, k + 2, s3, s2, k, k + 2))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
