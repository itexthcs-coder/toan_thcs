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

def bt_dang17_p4_b6_c1_ds6(self):
    c = random.choice([25, 30, 40])
    e = 5
    # 1 gio = 3600 giay; 1 ngay = 24 gio -> let's ask 1 phut (60s) and 1 gio (3600s)
    m_star = random.choice([5, 6])
    ratio = random.choice([10, 12])
    k_mass = m_star * ratio

    noidungcauhoi = (
        """Giải các bài toán khoa học sau bằng cách dùng các phép tính với lũy thừa của $10$:
\\begin{enumEX}[a)]{1}
\\item Một hành tinh có khối lượng khoảng $%s \\cdot 10^{20}$ tấn. Một ngôi sao mỗi giây tiêu thụ $%s \\cdot 10^6$ tấn khí hydrogen. Hỏi ngôi sao cần bao nhiêu giây để tiêu thụ một lượng khí hydrogen bằng khối lượng hành tinh đó?
\\item Mỗi giây cơ thể con người tạo ra khoảng $%s \\cdot 10^5$ tế bào hồng cầu. Hỏi trong $1$ giờ ($3\\,600$ giây), cơ thể tạo ra bao nhiêu tế bào hồng cầu?
\\end{enumEX}"""
        % (k_mass, m_star, c)
    )

    per_h = c * 3600
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thời gian cần thiết là:\\\\
$(%s \\cdot 10^{20}) : (%s \\cdot 10^6) = (%s : %s) \\cdot (10^{20} : 10^6) = %s \\cdot 10^{14}$ (giây).
\\item Trong $1$ giờ ($3\\,600$ giây), số tế bào hồng cầu tạo ra là:\\\\
$3\\,600 \\cdot %s \\cdot 10^5 = %s \\cdot 10^5 = %s \\cdot 10^3 \\cdot 10^5 = %s \\cdot 10^8$ (tế bào).
\\end{enumEX}"""
        % (k_mass, m_star, k_mass, m_star, ratio, c, fmt_int_space(per_h), per_h // 1000, per_h // 1000)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
