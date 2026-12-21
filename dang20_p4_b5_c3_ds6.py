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

def bt_dang20_p4_b5_c3_ds6(self):
    t0 = random.randint(4, 9)
    h1 = random.choice([4, 5, 6])
    r1 = random.choice([3, 4, 5])
    t1 = t0 - h1 * r1
    h2 = random.choice([3, 4, 5])
    r2 = random.choice([2, 3, 4])
    t2 = t1 + h2 * r2
    k = random.choice([3, 4])
    t_future = t2 + k * r2

    noidungcauhoi = (
        "Tại một trạm quan trắc khí tượng, nhiệt độ lúc $0\\text{ giờ}$ là $%s^\\circ\\text{C}$. Trong $%s$ giờ đầu, nhiệt độ giảm đều xuống đến mức $%s^\\circ\\text{C}$. Trong $%s$ giờ tiếp theo, nhiệt độ tăng đều lên đến mức $%s^\\circ\\text{C}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng phép chia số nguyên để tính tốc độ thay đổi nhiệt độ trung bình mỗi giờ ở giai đoạn $1$ (giảm) và giai đoạn $2$ (tăng).\n"
        "\\item Tính hiệu giữa tốc độ thay đổi ở giai đoạn $2$ và giai đoạn $1$. Nếu tiếp tục giữ tốc độ như giai đoạn $2$ trong $%s$ giờ nữa thì nhiệt độ đạt bao nhiêu độ C?\n"
        "\\end{enumEX}"
        % (t0, h1, t1, h2, t2, k)
    )

    d1 = t1 - t0
    d2 = t2 - t1
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tốc độ thay đổi nhiệt độ trung bình mỗi giờ:\\\\"
        "- Giai đoạn $1$: tổng thay đổi là $(%s) - %s = %s^\\circ\\text{C}$. Tốc độ trung bình mỗi giờ là $(%s) : %s = -%s^\\circ\\text{C}$/giờ.\\\\"
        "- Giai đoạn $2$: tổng thay đổi là $%s - (%s) = +%s^\\circ\\text{C}$. Tốc độ trung bình mỗi giờ là $%s : %s = %s^\\circ\\text{C}$/giờ.\n"
        "\\item Hiệu giữa tốc độ giai đoạn $2$ và giai đoạn $1$ là: $%s - (-%s) = %s^\\circ\\text{C}$/giờ.\\\\"
        "Nếu tiếp tục tăng $%s^\\circ\\text{C}$/giờ trong $%s$ giờ nữa, nhiệt độ sẽ đạt:\\\\"
        "$%s + %s \\cdot %s = %s^\\circ\\text{C}$."
        "\n\\end{enumEX}"
        % (t1, t0, d1, d1, h1, r1,
           t2, t1, d2, d2, h2, r2,
           r2, r1, r2 + r1,
           r2, k, fmt_p(t2), k, r2, t_future)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
