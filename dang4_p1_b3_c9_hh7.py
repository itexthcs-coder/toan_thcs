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

def bt_dang4_p1_b3_c9_hh7(self):
    # Dạng 4: Nhận biết cách kiểm tra nhanh ba độ dài có lập thành tam giác hay không
    ask = random.choice(['max_side', 'min_side'])
    if ask == 'max_side':
        noidungcauhoi = ('Để kiểm tra nhanh ba độ dài có phải là độ dài ba cạnh của một tam giác hay không, ta chỉ cần kiểm tra điều kiện nào sau đây?')
        da = 'Độ dài lớn nhất có nhỏ hơn tổng hai độ dài còn lại hay không'
        distractors = [
            'Độ dài lớn nhất có bằng tổng hai độ dài còn lại hay không',
            'Độ dài lớn nhất có lớn hơn tổng hai độ dài còn lại hay không',
            'Độ dài lớn nhất có nhỏ hơn hiệu hai độ dài còn lại hay không'
        ]
        loigiai = ('Theo chú ý trong bài học: Để kiểm tra ba độ dài có là độ dài ba cạnh của một tam giác hay không, ta chỉ cần so sánh độ dài lớn nhất có nhỏ hơn tổng hai độ dài còn lại hay không.')
    else:
        noidungcauhoi = ('Khi so sánh độ dài nhỏ nhất với hai độ dài còn lại để kiểm tra xem ba độ dài đó có là ba cạnh của một tam giác hay không, ta cần kiểm tra điều kiện gì?')
        da = 'Độ dài nhỏ nhất có lớn hơn hiệu hai độ dài còn lại hay không'
        distractors = [
            'Độ dài nhỏ nhất có nhỏ hơn hiệu hai độ dài còn lại hay không',
            'Độ dài nhỏ nhất có bằng hiệu hai độ dài còn lại hay không',
            'Độ dài nhỏ nhất có lớn hơn tổng hai độ dài còn lại hay không'
        ]
        loigiai = ('Theo chú ý trong bài học: Ba độ dài tạo thành ba cạnh của một tam giác nếu độ dài nhỏ nhất lớn hơn hiệu hai độ dài còn lại (lấy cạnh lớn trừ cạnh nhỏ hơn trong hai cạnh kia).')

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
