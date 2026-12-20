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

def bt_dang17_p4_b5_c1_ds6(self):
    phut = random.choice([7, 8, 9])
    giay = random.randint(12, 35)
    tong_giay = phut * 60 + giay
    v = 300000
    quang_duong = tong_giay * v
    quang_duong_2 = quang_duong + 1200000

    noidungcauhoi = (
        """Ánh sáng truyền từ một ngôi sao đến trạm quan sát mất khoảng $%s$ phút $%s$ giây, biết mỗi giây ánh sáng đi được khoảng $300\\,000\\text{ km}$.
\\begin{enumEX}[a)]{1}
\\item Đổi thời gian truyền ánh sáng nói trên ra đơn vị giây.
\\item Tính khoảng cách từ ngôi sao đó đến trạm quan sát theo đơn vị ki-lô-mét.
\\end{enumEX}"""
        % (phut, giay)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Vì $1$ phút $= 60$ giây nên $%s$ phút $= %s \\cdot 60 = %s$ (giây).\\\\
Tổng thời gian ánh sáng truyền đi là: $%s + %s = %s$ (giây).
\\item Khoảng cách từ ngôi sao đến trạm quan sát là:\\\\
$%s \\cdot 300\\,000 = %s\\text{ (km)}$.
\\end{enumEX}"""
        % (phut, phut, phut * 60, phut * 60, giay, tong_giay, tong_giay, fmt_int_space(quang_duong))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
