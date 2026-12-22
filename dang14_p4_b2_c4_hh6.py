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

def bt_dang14_p4_b2_c4_hh6(self):
    a0 = random.randint(4, 12)
    b0 = random.randint(5, 14)
    c0 = random.randint(3, 9)
    cv_thoi = 4 * a0
    cv_hcn = 2 * (a0 + b0)
    cv_tc = a0 + b0 + 2 * c0
    tong_3 = cv_thoi + cv_hcn + cv_tc

    noidungcauhoi = (
        'Cho một hình thoi có cạnh bằng $a$, một hình chữ nhật có hai kích thước là $a$ và $b$, và một hình thang cân có hai đáy là $a, b$ cùng độ dài mỗi cạnh bên là $c$ (với $a, b, c \\in \\mathbb{N}^*$, đơn vị cm).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh rằng tổng chu vi của hình thoi và hình chữ nhật luôn chia hết cho $2$ với mọi số tự nhiên $a, b$.\n'
        '\\item Chứng minh rằng tổng chu vi của cả ba hình trên bằng $7a + 3b + 2c$, và hiệu giữa chu vi hình thoi với tổng hai cạnh đáy của hình thang cân không phụ thuộc vào $c$.\n'
        '\\item Tính tổng chu vi cả ba hình khi $a = %s\\text{ cm}$, $b = %s\\text{ cm}$, $c = %s\\text{ cm}$.\n'
        '\\end{enumEX}' % (a0, b0, c0)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chu vi hình thoi cạnh $a$ là $4a$; chu vi hình chữ nhật kích thước $a$ và $b$ là $2(a + b) = 2a + 2b$.\\\\\n'
        'Tổng chu vi của hai hình là: $4a + 2(a + b) = 6a + 2b = 2(3a + b)$.\\\\\n'
        'Vì $2(3a + b)$ có thừa số $2$ (với $a, b \\in \\mathbb{N}^*$) nên tổng chu vi hai hình luôn chia hết cho $2$.\n'
        '\\item Chu vi hình thang cân là $a + b + 2c$.\\\\\n'
        'Tổng chu vi cả ba hình là: $4a + (2a + 2b) + (a + b + 2c) = 7a + 3b + 2c$.\\\\\n'
        'Hiệu giữa chu vi hình thoi và tổng độ dài hai cạnh đáy hình thang cân là $4a - (a + b) = 3a - b$, biểu thức này không chứa $c$ nên không phụ thuộc vào $c$.\n'
        '\\item Khi $a = %s\\text{ cm}, b = %s\\text{ cm}, c = %s\\text{ cm}$:\\\\\n'
        '- Chu vi hình thoi: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '- Chu vi hình chữ nhật: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        '- Chu vi hình thang cân: $%s + %s + 2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi ba hình là: $%s + %s + %s = %s\\text{ (cm)}$ (kiểm tra theo công thức: $7 \\cdot %s + 3 \\cdot %s + 2 \\cdot %s = %s + %s + %s = %s\\text{ cm}$).\n'
        '\\end{enumEX}' % (
            a0, b0, c0,
            a0, cv_thoi, a0, b0, cv_hcn, a0, b0, c0, cv_tc,
            cv_thoi, cv_hcn, cv_tc, tong_3, a0, b0, c0, 7 * a0, 3 * b0, 2 * c0, tong_3
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
