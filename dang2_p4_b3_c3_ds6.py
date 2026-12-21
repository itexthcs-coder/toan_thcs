# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang2_p4_b3_c3_ds6(self):
    a = random.randint(25, 65)
    b = random.randint(15, 45)
    c = random.randint(18, 55)
    d = random.randint(30, 80)
    e = random.randint(20, 60)
    pos_sum = d + e
    neg_sum = a + b + c
    ans = pos_sum - neg_sum

    noidungcauhoi = (
        "Cho tổng đại số $P = (-%s) - (+%s) + (-%s) - (-%s) + %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Viết biểu thức $P$ dưới dạng dãy tính không có dấu ngoặc.\n"
        "\\item Thay đổi vị trí các số hạng kèm theo dấu của chúng rồi đặt dấu ngoặc có dấu $-$ đứng trước để nhóm tất cả các số hạng mang dấu $-$ và tính giá trị của $P$.\n"
        "\\end{enumEX}"
        % (a, b, c, d, e)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng quy tắc bỏ dấu ngoặc trong trường hợp đơn giản:\\\\"
        "$P = -%s - %s - %s + %s + %s$.\n"
        "\\item Đưa các số hạng mang dấu $+$ lên đầu rồi đặt dấu ngoặc có dấu $-$ đằng trước cho các số hạng còn lại:\\\\"
        "$P = %s + %s - %s - %s - %s = (%s + %s) - (%s + %s + %s)$\\\\"
        "$= %s - %s = %s$."
        "\n\\end{enumEX}"
        % (a, b, c, d, e,
           d, e, a, b, c, d, e, a, b, c,
           pos_sum, neg_sum, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
