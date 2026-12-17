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

def bt_dang2_p1_b4_c9_hh7(self):
    ask = random.choice(['name', 'ratio'])
    if ask == 'name':
        noidungcauhoi = ('Điểm đồng quy của ba đường trung tuyến trong một tam giác được gọi là gì của tam giác đó?')
        da = 'Trọng tâm của tam giác'
        distractors = [
            'Trực tâm của tam giác',
            'Tâm đường tròn ngoại tiếp tam giác',
            'Trung điểm cạnh đáy của tam giác'
        ]
        loigiai = ('Theo chú ý của Định lí 1: Ba đường trung tuyến của một tam giác cùng đi qua một điểm, điểm đồng quy đó gọi là trọng tâm của tam giác.')
    else:
        noidungcauhoi = ('Theo định lí về sự đồng quy của ba đường trung tuyến, trọng tâm của một tam giác cách mỗi đỉnh một khoảng bằng bao nhiêu lần độ dài đường trung tuyến đi qua đỉnh ấy?')
        da = '$\\dfrac{2}{3}$'
        distractors = ['$\\dfrac{1}{3}$', '$\\dfrac{1}{2}$', '$\\dfrac{3}{2}$']
        loigiai = ('Theo Định lí 1: Ba đường trung tuyến của một tam giác cùng đi qua một điểm. Điểm đó cách mỗi đỉnh một khoảng bằng $\\dfrac{2}{3}$ độ dài đường trung tuyến đi qua đỉnh ấy.')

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
