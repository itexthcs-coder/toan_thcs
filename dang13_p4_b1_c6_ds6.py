# -*- coding: utf-8 -*-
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
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang13_p4_b1_c6_ds6(self):
    # Dạng 13: Thêm cùng một số nguyên m vào tử và mẫu để được phân số mới bằng phân số p/q
    pairs = [(2, 3), (3, 4), (2, 5), (3, 5), (4, 5)]
    p, q = random.choice(pairs)
    k = random.choice([4, 5, 6])
    m = random.choice([3, 4, 5, 6, -3, -4])
    a = p * k - m
    b = q * k - m
    while a <= 0 or b <= 0 or Fraction(a, b) == Fraction(p, q):
        m = 3
        a = p * k - m
        b = q * k - m

    noidungcauhoi = (
        'Cho phân số $\\dfrac{%s}{%s}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phải cùng thêm vào cả tử số và mẫu số của phân số trên cùng một số nguyên $m$ bằng bao nhiêu để được phân số mới bằng phân số $\\dfrac{%s}{%s}$?\n'
        '\\item Kiểm tra lại kết quả vừa tìm được bằng quy tắc bằng nhau của hai phân số và rút gọn phân số mới tạo thành.\n'
        '\\end{enumEX}'
        % (a, b, p, q)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi cùng cộng thêm số nguyên $m$ vào cả tử số và mẫu số (điều kiện $%s + m \\neq 0$), ta được phân số mới là $\\dfrac{%s + m}{%s + m}$.\\\\\n'
        'Theo đề bài: $\\dfrac{%s + m}{%s + m} = \\dfrac{%s}{%s}$.\\\\\n'
        'Áp dụng quy tắc bằng nhau của hai phân số:\\\\\n'
        '$(%s + m) \\cdot %s = (%s + m) \\cdot %s$\\\\\n'
        '$%s + %sm = %s + %sm$\\\\\n'
        '$(%s - %s)m = %s - %s \\Rightarrow %sm = %s \\Rightarrow m = %s$.\n'
        '\\item Với $m = %s$, phân số mới là $\\dfrac{%s + (%s)}{%s + (%s)} = \\dfrac{%s}{%s}$.\\\\\n'
        'Kiểm tra tích chéo: $%s \\cdot %s = %s = %s \\cdot %s$; đồng thời rút gọn $\\dfrac{%s}{%s}$ bằng cách chia cả tử và mẫu cho $%s$ ta thu được đúng phân số $\\dfrac{%s}{%s}$.\n'
        '\\end{enumEX}'
        % (b, a, b, a, b, p, q, a, q, b, p, q * a, q, p * b, p, q, p, p * b, q * a, q - p, p * b - q * a, m, m, a, m, b, m, a + m, b + m, a + m, q, (a + m) * q, b + m, p, a + m, b + m, k, p, q)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
