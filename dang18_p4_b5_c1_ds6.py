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

def bt_dang18_p4_b5_c1_ds6(self):
    q1 = random.randint(610, 680) * 10000
    q2 = random.randint(320, 390) * 10000
    dau_nam = q1 + q2
    tb_cuoi = random.randint(580, 650) * 10000
    cuoi_nam = 2 * tb_cuoi
    ke_hoach = dau_nam + cuoi_nam

    noidungcauhoi = (
        """Số khách du lịch đến một khu di tích trong quý I và quý II của một năm lần lượt là $%s$ lượt người và $%s$ lượt người. Để hoàn thành kế hoạch cả năm đón $%s$ lượt khách du lịch:
\\begin{enumEX}[a)]{1}
\\item Trong hai quý đầu năm, khu di tích đã đón được tổng cộng bao nhiêu lượt khách? Hai quý cuối năm còn phải phấn đấu đón thêm bao nhiêu lượt khách?
\\item Nếu chia đều số khách cần đón trong hai quý cuối năm cho quý III và quý IV thì trung bình mỗi quý cuối năm cần đón bao nhiêu lượt khách?
\\end{enumEX}"""
        % (fmt_int_space(q1), fmt_int_space(q2), fmt_int_space(ke_hoach))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng số lượt khách trong hai quý đầu năm là: $%s + %s = %s$ (lượt người).\\\\
Số lượt khách cần đón thêm trong hai quý cuối năm là: $%s - %s = %s$ (lượt người).
\\item Trung bình mỗi quý cuối năm cần đón số lượt khách là:\\\\
$%s : 2 = %s$ (lượt người).
\\end{enumEX}"""
        % (
            fmt_int_space(q1), fmt_int_space(q2), fmt_int_space(dau_nam),
            fmt_int_space(ke_hoach), fmt_int_space(dau_nam), fmt_int_space(cuoi_nam),
            fmt_int_space(cuoi_nam), fmt_int_space(tb_cuoi),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
