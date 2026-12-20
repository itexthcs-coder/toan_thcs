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

def bt_dang20_p4_b4_c1_ds6(self):
    ban_dau = random.randint(450, 750)
    bom1 = random.randint(250, 420)
    xa1 = random.randint(180, 320)
    bom2 = random.randint(150, 280)
    cuoi = ban_dau + bom1 - xa1 + bom2
    suc_chua = cuoi + random.randint(180, 360)
    can_them = suc_chua - cuoi

    noidungcauhoi = (
        """Một bể chứa nước sạch có sức chứa tối đa $%s$ lít. Lúc $6$ giờ sáng, trong bể đang có $%s$ lít nước. Trong buổi sáng, máy bơm bơm thêm $%s$ lít vào bể; đến trưa người ta xả ra $%s$ lít để sử dụng và buổi chiều lại bơm thêm $%s$ lít vào bể.
\\begin{enumEX}[a)]{1}
\\item Cuối ngày, trong bể đang chứa bao nhiêu lít nước?
\\item Để bể chứa đầy nước tối đa, cần bơm thêm bao nhiêu lít nước nữa?
\\end{enumEX}"""
        % (fmt_int_space(suc_chua), fmt_int_space(ban_dau), fmt_int_space(bom1), fmt_int_space(xa1), fmt_int_space(bom2))
    )

    sau_sang = ban_dau + bom1
    sau_trua = sau_sang - xa1
    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Lượng nước trong bể sau buổi sáng là: $%s + %s = %s$ (lít).\\\\
Lượng nước còn lại sau khi xả buổi trưa là: $%s - %s = %s$ (lít).\\\\
Lượng nước trong bể vào cuối ngày là: $%s + %s = %s$ (lít).
\\item Để bể chứa đầy $%s$ lít nước, cần bơm thêm:\\\\
$%s - %s = %s$ (lít).
\\end{enumEX}"""
        % (
            fmt_int_space(ban_dau), fmt_int_space(bom1), fmt_int_space(sau_sang),
            fmt_int_space(sau_sang), fmt_int_space(xa1), fmt_int_space(sau_trua),
            fmt_int_space(sau_trua), fmt_int_space(bom2), fmt_int_space(cuoi),
            fmt_int_space(suc_chua), fmt_int_space(suc_chua), fmt_int_space(cuoi), fmt_int_space(can_them),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
