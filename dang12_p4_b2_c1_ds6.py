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

def bt_dang12_p4_b2_c1_ds6(self):
    # Bảng nhị phân nhỏ 1..7 và chuyển đổi 2 số nhị phân sang thập phân
    configs = [
        ('101', 5, '1010', 10),
        ('110', 6, '1101', 13),
        ('111', 7, '1011', 11),
    ]
    b1, v1, b2, v2 = random.choice(configs)

    noidungcauhoi = (
        """Trong khoa học máy tính, người ta dùng \\textbf{hệ nhị phân} để biểu diễn các số tự nhiên (chẳng hạn số $100$ trong hệ nhị phân biểu diễn số $4$, số $1001$ biểu diễn số $9$ trong hệ thập phân).
\\begin{enumEX}[a)]{1}
\\item Hệ nhị phân sử dụng những chữ số nào? Trong hai dãy kí tự $1011$ và $1021$, dãy nào là cách viết một số trong hệ nhị phân? Vì sao?
\\item Biết giá trị của mỗi vị trí từ phải sang trái trong hệ nhị phân lần lượt gấp $2$ lần hàng trước nó (tức là các hàng đơn vị $1$, hàng $2$, hàng $4$, hàng $8$, tương tự hệ thập phân là $1, 10, 100, 1\\,000$). Hãy biểu diễn các số nhị phân $%s$ và $%s$ sang hệ thập phân.
\\end{enumEX}"""
        % (b1, b2)
    )

    if b1 == '101':
        g1 = '$101 = (1 \\cdot 4) + (0 \\cdot 2) + (1 \\cdot 1) = 5$'
    elif b1 == '110':
        g1 = '$110 = (1 \\cdot 4) + (1 \\cdot 2) + (0 \\cdot 1) = 6$'
    else:
        g1 = '$111 = (1 \\cdot 4) + (1 \\cdot 2) + (1 \\cdot 1) = 7$'

    if b2 == '1010':
        g2 = '$1010 = (1 \\cdot 8) + (0 \\cdot 4) + (1 \\cdot 2) + (0 \\cdot 1) = 10$'
    elif b2 == '1101':
        g2 = '$1101 = (1 \\cdot 8) + (1 \\cdot 4) + (0 \\cdot 2) + (1 \\cdot 1) = 13$'
    else:
        g2 = '$1011 = (1 \\cdot 8) + (0 \\cdot 4) + (1 \\cdot 2) + (1 \\cdot 1) = 11$'

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Hệ nhị phân chỉ dùng hai chữ số là $0$ và $1$.\\\\
Do đó dãy $1011$ là một số trong hệ nhị phân (chỉ gồm $0$ và $1$); còn dãy $1021$ không phải là số trong hệ nhị phân vì có chứa chữ số $2$.
\\item Đổi sang hệ thập phân theo giá trị các hàng ($8; 4; 2; 1$):
\\begin{itemize}
\\item %s.
\\item %s.
\\end{itemize}
\\end{enumEX}"""
        % (g1, g2)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
