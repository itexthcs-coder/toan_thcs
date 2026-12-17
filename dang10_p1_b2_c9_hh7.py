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

def bt_dang10_p1_b2_c9_hh7(self):
    # Dạng 10: Phân biệt khẳng định đúng/sai về khái niệm đường vuông góc, đường xiên và khoảng cách
    ask_wrong = random.choice([True, False])
    if ask_wrong:
        noidungcauhoi = ('Trong các phát biểu sau về đường vuông góc và đường xiên kẻ từ điểm $A$ đến đường thẳng $d$, phát biểu nào \\textbf{sai}?')
        da = 'Khoảng cách từ điểm $A$ đến đường thẳng $d$ là độ dài một đường xiên bất kì kẻ từ $A$ đến $d$'
        distractors = [
            'Nếu $A \\in d$ thì khoảng cách từ điểm $A$ đến đường thẳng $d$ bằng $0$',
            'Nếu $A \\notin d$, trong các đoạn thẳng nối $A$ với một điểm thuộc $d$, đoạn vuông góc là đoạn ngắn nhất',
            'Từ một điểm nằm ngoài đường thẳng $d$, chỉ kẻ được duy nhất một đường vuông góc đến $d$'
        ]
        loigiai = ('Khoảng cách từ một điểm $A$ nằm ngoài đường thẳng $d$ đến $d$ là độ dài đoạn vuông góc hạ từ $A$ xuống $d$, không phải độ dài đường xiên. Do đó phát biểu sai là phương án chọn.')
    else:
        noidungcauhoi = ('Trong các phát biểu sau về đường vuông góc và đường xiên kẻ từ một điểm đến một đường thẳng, phát biểu nào \\textbf{đúng}?')
        da = 'Độ dài của một đường xiên bất kì kẻ từ điểm ngoài đường thẳng luôn lớn hơn khoảng cách từ điểm đó đến đường thẳng'
        distractors = [
            'Hai đường xiên bất kì kẻ từ một điểm đến một đường thẳng luôn có độ dài bằng nhau',
            'Đường xiên nối từ điểm $A$ đến $d$ có thể ngắn hơn đoạn vuông góc hạ từ $A$ xuống $d$',
            'Nếu điểm $A$ nằm trên đường thẳng $d$ thì không xác định được khoảng cách từ $A$ đến $d$'
        ]
        loigiai = ('Vì khoảng cách từ điểm $A$ ngoài $d$ đến $d$ bằng độ dài đường vuông góc $AH$, mà mọi đường xiên $AM$ đều lớn hơn đường vuông góc $AH$, nên độ dài đường xiên luôn lớn hơn khoảng cách.')

    list_1 = ['\\True ' + da] + distractors
    random.shuffle(list_1)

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
