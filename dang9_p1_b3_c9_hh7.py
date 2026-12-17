# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang9_p1_b3_c9_hh7(self):
    # Dạng 9: Nhận biết trường hợp tổng hai đoạn thẳng bằng đoạn thứ ba (ba điểm thẳng hàng)
    a, b = random.choice([(3, 5), (4, 7), (5, 8), (Decimal('2.5'), Decimal('4.5'))])
    c = a + b

    noidungcauhoi = ('Bạn Nam có ba thanh gỗ dài lần lượt là $%s\\text{ cm}$; $%s\\text{ cm}$ và $%s\\text{ cm}$. Khi ghép ba đầu mút của chúng lại với nhau, kết luận nào sau đây đúng?' % (fmt_num(a), fmt_num(b), fmt_num(c)))
    da = 'Không ghép được thành một tam giác vì $%s + %s = %s$' % (fmt_num(a), fmt_num(b), fmt_num(c))
    distractors = [
        'Ghép được thành một tam giác cân',
        'Ghép được thành một tam giác vuông có cạnh huyền là $%s\\text{ cm}$' % fmt_num(c),
        'Ghép được thành một tam giác thường vì $%s + %s > %s$' % (fmt_num(a), fmt_num(c), fmt_num(b))
    ]
    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

    loigiai = ('Để ba độ dài lập thành ba cạnh của một tam giác thì độ dài lớn nhất phải nhỏ hơn hẳn tổng hai độ dài còn lại. Ở đây $%s + %s = %s$ (ba điểm đầu mút sẽ thẳng hàng), nên không ghép được thành một tam giác.' % (fmt_num(a), fmt_num(b), fmt_num(c)))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
