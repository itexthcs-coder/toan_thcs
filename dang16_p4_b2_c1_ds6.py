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

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang16_p4_b2_c1_ds6(self):
    a = random.randint(2, 7)
    b = random.randint(2, 7)
    c = random.randint(2, 7)
    tong_tien = a * 100 + b * 10 + c
    tong_to = a + b + c
    # Bác Hoa đưa (a + 1) tờ 100 nghìn cho người bán, hỏi người bán phải trả lại bao nhiêu nghìn đồng?
    tien_dua = (a + 1) * 100
    tien_thua = tien_dua - tong_tien

    noidungcauhoi = (
        """Bác Hoa đi chợ và chỉ mang ba loại tiền có mệnh giá: $1\\text{ nghìn}$ ($1\\,000$ đồng), $10\\text{ nghìn}$ ($10\\,000$ đồng) và $100\\text{ nghìn}$ ($100\\,000$ đồng). Tổng số tiền bác phải trả là $%s$ nghìn đồng.
\\begin{enumEX}[a)]{1}
\\item Nếu mỗi loại tiền bác mang theo không quá $9$ tờ và người bán không phải trả lại tiền thừa thì bác Hoa phải trả bao nhiêu tờ tiền mỗi loại?
\\item Nếu bác Hoa trả bằng đúng $%s$ tờ loại $100\\text{ nghìn}$ đồng (không dùng hai loại tiền kia) thì người bán phải trả lại bác bao nhiêu tiền thừa (theo đơn vị nghìn đồng)?
\\end{enumEX}"""
        % (str(tong_tien), str(a + 1))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Biểu diễn số $%s$ thành tổng giá trị các chữ số:\\\\
$%s = (%s \\cdot 100) + (%s \\cdot 10) + %s$.\\\\
Vì mỗi loại tiền không quá $9$ tờ nên số tờ loại $100\\text{ nghìn}$, $10\\text{ nghìn}$ và $1\\text{ nghìn}$ tương ứng với các chữ số hàng trăm, hàng chục và hàng đơn vị của $%s$.\\\\
Vậy bác Hoa phải trả: $%s$ tờ $100\\text{ nghìn}$ đồng, $%s$ tờ $10\\text{ nghìn}$ đồng và $%s$ tờ $1\\text{ nghìn}$ đồng (tổng cộng $%s$ tờ).
\\item Số tiền $%s$ tờ loại $100\\text{ nghìn}$ đồng là: $%s \\cdot 100 = %s$ (nghìn đồng).\\\\
Số tiền thừa người bán phải trả lại bác Hoa là:\\\\
$%s - %s = %s$ (nghìn đồng, tức $%s$ đồng).
\\end{enumEX}"""
        % (str(tong_tien), str(tong_tien), str(a), str(b), str(c), str(tong_tien),
           str(a), str(b), str(c), str(tong_to),
           str(a + 1), str(a + 1), str(tien_dua),
           str(tien_dua), str(tong_tien), str(tien_thua), fmt_int_space(tien_thua * 1000))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
