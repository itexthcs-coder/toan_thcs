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

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang16_p4_b4_c1_ds6(self):
    y2019 = 96000000 + random.randint(215, 785) * 1000 + random.randint(105, 895)
    tang = random.randint(710, 980) * 1000 + random.randint(105, 895)
    y2020 = y2019 + tang
    target = 98000000
    if y2020 >= target:
        cmp_msg = "đã vượt mốc $98\\,000\\,000$ người (nhiều hơn $%s$ người)" % fmt_int_space(y2020 - target)
    else:
        cmp_msg = "còn thiếu $%s$ người nữa mới đạt mốc $98\\,000\\,000$ người" % fmt_int_space(target - y2020)

    noidungcauhoi = (
        """Theo số liệu thống kê, dân số của một quốc gia năm 2019 là $%s$ người. Sang năm 2020, dân số nước này tăng thêm $%s$ người so với năm 2019.
\\begin{enumEX}[a)]{1}
\\item Tính dân số của quốc gia đó vào năm 2020.
\\item So sánh dân số năm 2020 vừa tính được với mốc $98\\,000\\,000$ người và tính độ chênh lệch giữa hai số này.
\\end{enumEX}"""
        % (fmt_int_space(y2019), fmt_int_space(tang))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Dân số của quốc gia đó vào năm 2020 là:\\\\
$%s + %s = %s$ (người).
\\item So với mốc $98\\,000\\,000$ người, dân số năm 2020 là $%s$ người nên %s.
\\end{enumEX}"""
        % (fmt_int_space(y2019), fmt_int_space(tang), fmt_int_space(y2020), fmt_int_space(y2020), cmp_msg)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
