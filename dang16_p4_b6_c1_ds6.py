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

def bt_dang16_p4_b6_c1_ds6(self):
    o = random.choice([8, 9, 10])
    hat_o = 2 ** (o - 1)
    tong_o = (2 ** o) - 1
    so_hat_1g = 40
    # Wait: let's ask clean exact arithmetic on ô thứ k and tổng k ô đầu, plus compare with 1000!
    noidungcauhoi = (
        """Trong truyền thuyết bàn cờ vua gồm $64$ ô, ô thứ nhất đặt $1$ hạt thóc, ô thứ hai đặt $2$ hạt thóc, ô thứ ba đặt $4$ hạt thóc, ô thứ tư đặt $8$ hạt thóc,... Cứ thế, số hạt thóc ở mỗi ô sau gấp đôi số hạt thóc ở ô liền trước.
\\begin{enumEX}[a)]{1}
\\item Viết dưới dạng lũy thừa của $2$ và tính giá trị cụ thể số hạt thóc ở ô thứ $7$ và ô thứ $%s$.
\\item Tính tổng số hạt thóc ở $%s$ ô đầu tiên trên bàn cờ rồi so sánh tổng đó với số hạt thóc của riêng ô thứ $%s$.
\\end{enumEX}"""
        % (o, o, o + 1)
    )

    hat_next = 2 ** o
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Quy luật: ô thứ $n$ có $2^{n - 1}$ hạt thóc.\\\\
- Ở ô thứ $7$ có: $2^6 = 64$ (hạt thóc).\\\\
- Ở ô thứ $%s$ có: $2^{%s} = %s$ (hạt thóc).
\\item Tổng số hạt thóc ở $%s$ ô đầu tiên là: $1 + 2 + 2^2 + \\dots + 2^{%s} = 2^{%s} - 1 = %s - 1 = %s$ (hạt thóc).\\\\
Số hạt thóc của riêng ô thứ $%s$ là $2^{%s} = %s$ hạt, nên tổng $%s$ ô đầu tiên ít hơn riêng ô thứ $%s$ đúng $1$ hạt.
\\end{enumEX}"""
        % (o, o - 1, hat_o, o, o - 1, o, fmt_int_space(hat_next), fmt_int_space(tong_o), o + 1, o, fmt_int_space(hat_next), o, o + 1)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
