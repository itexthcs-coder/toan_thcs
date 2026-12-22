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

def bt_dang11_p4_b6_c1_ds6(self):
    a1, a2 = random.choice([(2, 3), (3, 4)])
    k1, k2 = sorted(random.sample(range(a2 + 1, 10), 2))

    def rep_str(k):
        return fmt_int_space(int('1' * k))

    def rep_sq_str(k):
        return fmt_int_space(int('1' * k) ** 2)

    def digit_sum_expr(k):
        seq = list(range(1, k + 1)) + list(range(k - 1, 0, -1))
        return ' + '.join(str(d) for d in seq)

    ra1, ra2 = rep_str(a1), rep_str(a2)
    rk1, rk2 = rep_str(k1), rep_str(k2)
    sq_a1, sq_a2 = rep_sq_str(a1), rep_sq_str(a2)
    sq_k1, sq_k2 = rep_sq_str(k1), rep_sq_str(k2)

    noidungcauhoi = (
        'Xét các phép tính bình phương của các số gồm toàn chữ số $1$: $%s^2$ và $%s^2$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính giá trị của $%s^2$ và $%s^2$. Từ đó dự đoán kết quả của $%s^2$ và $%s^2$.\n'
        '\\item Tính tổng các chữ số của $%s^2$ và $%s^2$, rồi viết các tổng đó dưới dạng lũy thừa bậc $2$.\n'
        '\\end{enumEX}'
        % (ra1, ra2, ra1, ra2, rk1, rk2, rk1, rk2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Thực hiện phép nhân: $%s^2 = %s \\cdot %s = %s$; $%s^2 = %s \\cdot %s = %s$.\\\\\n'
        'Dự đoán quy luật (đối xứng tăng từ $1$ đến số lượng chữ số $1$ rồi giảm về $1$):\\\\\n'
        '$%s^2 = %s$ (kiểm tra bằng phép nhân: đúng);\\\\\n'
        '$%s^2 = %s$.\n'
        '\\item Tổng các chữ số của $%s^2 = %s$ là: $%s = %s = %s^2$.\\\\\n'
        'Tổng các chữ số của $%s^2 = %s$ là: $%s = %s = %s^2$.\n'
        '\\end{enumEX}'
        % (ra1, ra1, ra1, sq_a1, ra2, ra2, ra2, sq_a2,
           rk1, sq_k1, rk2, sq_k2,
           rk1, sq_k1, digit_sum_expr(k1), k1 * k1, k1,
           rk2, sq_k2, digit_sum_expr(k2), k2 * k2, k2)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
