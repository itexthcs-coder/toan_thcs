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

def bt_dang19_p4_b3_c3_ds6(self):
    s0 = random.randint(25, 60)
    t1 = random.randint(15, 32)
    t2 = random.randint(8, 20)
    c1 = random.randint(12, 24)
    c2 = random.randint(10, 22)
    c3 = random.randint(5, 14)
    tot_thu = t1 + t2
    tot_chi = c1 + c2 + c3
    s_end = s0 + tot_thu - tot_chi
    delta = tot_thu - tot_chi

    noidungcauhoi = (
        "Đầu quý, quỹ dự phòng của một gia đình có $%s$ triệu đồng. Trong quý, gia đình có hai khoản thu thêm là $%s$ triệu đồng và $%s$ triệu đồng; đồng thời phát sinh ba khoản chi lần lượt là $%s$ triệu đồng, $%s$ triệu đồng và $%s$ triệu đồng.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy viết hai biểu thức tương đương để tính số tiền quỹ còn lại cuối quý: một biểu thức không dùng dấu ngoặc cho ba khoản chi và một biểu thức có đặt dấu ngoặc với dấu $-$ đứng trước nhóm ba khoản chi.\n"
        "\\item Tính số tiền quỹ còn lại cuối quý và cho biết tổng thu thêm trong quý nhiều hơn hay ít hơn tổng chi tiêu bao nhiêu triệu đồng?\n"
        "\\end{enumEX}"
        % (s0, t1, t2, c1, c2, c3)
    )

    delta_desc = "nhiều hơn tổng chi tiêu $%s$ triệu đồng" % delta if delta > 0 else ("ít hơn tổng chi tiêu $%s$ triệu đồng" % (-delta) if delta < 0 else "bằng đúng tổng chi tiêu")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hai biểu thức biểu thị số tiền quỹ cuối quý (triệu đồng) là:\\\\"
        "- Dạng không ngoặc cho các khoản chi: $Q = %s + (%s + %s) - %s - %s - %s$.\\\\"
        "- Dạng đặt dấu ngoặc có dấu $-$ đứng trước cho ba khoản chi:\\\\"
        "$Q = %s + (%s + %s) - (%s + %s + %s)$.\n"
        "\\item Tính tổng thu thêm: $%s + %s = %s$ (triệu đồng); tổng chi tiêu: $%s + %s + %s = %s$ (triệu đồng).\\\\"
        "Số tiền quỹ cuối quý là: $Q = %s + %s - %s = %s$ (triệu đồng).\\\\"
        "Hiệu giữa tổng thu và tổng chi là: $%s - %s = %s$ (triệu đồng), tức là tổng thu thêm %s."
        "\n\\end{enumEX}"
        % (s0, t1, t2, c1, c2, c3,
           s0, t1, t2, c1, c2, c3,
           t1, t2, tot_thu, c1, c2, c3, tot_chi,
           s0, tot_thu, tot_chi, s_end,
           tot_thu, tot_chi, delta, delta_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
