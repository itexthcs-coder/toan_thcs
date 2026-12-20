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

def bt_dang19_p4_b2_c1_ds6(self):
    # Câu a: N1 từ 115..180 -> tính tổng số chữ số dùng để đánh số trang 1..N1
    # Câu b: Cho M chữ số = 9 + 180 + 3*(N2 - 99) với N2 từ 110..195 -> tìm số trang N2
    N1 = random.randint(115, 175)
    ans_a = 9 + 180 + 3 * (N1 - 99)

    N2 = random.choice([125, 136, 148, 160, 184])
    M = 9 + 180 + 3 * (N2 - 99)

    noidungcauhoi = (
        """Trong một nhà xuất bản, người ta đánh số trang các cuốn sách bằng các số tự nhiên liên tiếp bắt đầu từ trang $1$ trong hệ thập phân.
\\begin{enumEX}[a)]{1}
\\item Một cuốn truyện dày $%s$ trang. Hỏi cần dùng tất cả bao nhiêu chữ số để đánh hết số trang của cuốn truyện đó?
\\item Để đánh số trang của một cuốn sách khác (bắt đầu từ trang $1$), người ta phải dùng tất cả $%s$ chữ số. Hỏi cuốn sách đó dày bao nhiêu trang?
\\end{enumEX}"""
        % (str(N1), str(M))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Chia các trang của cuốn truyện $%s$ trang theo số chữ số:
\\begin{itemize}
\\item Từ trang $1$ đến trang $9$ ($9$ trang có $1$ chữ số): cần $9 \\cdot 1 = 9$ chữ số.
\\item Từ trang $10$ đến trang $99$ ($99 - 10 + 1 = 90$ trang có $2$ chữ số): cần $90 \\cdot 2 = 180$ chữ số.
\\item Từ trang $100$ đến trang $%s$ ($%s - 100 + 1 = %s$ trang có $3$ chữ số): cần $%s \\cdot 3 = %s$ chữ số.
\\end{itemize}
Tổng số chữ số cần dùng là: $9 + 180 + %s = %s$ (chữ số).
\\item Số chữ số dùng để đánh các trang có $1$ và $2$ chữ số (từ trang $1$ đến trang $99$) là: $9 + 180 = 189$ (chữ số).\\\\
Vì $%s > 189$ nên cuốn sách có các trang đánh bằng số có $3$ chữ số.\\\\
Số chữ số còn lại dùng để đánh các trang có $3$ chữ số là: $%s - 189 = %s$ (chữ số).\\\\
Số trang có $3$ chữ số là: $%s : 3 = %s$ (trang).\\\\
Vậy cuốn sách đó dày: $99 + %s = %s$ (trang).
\\end{enumEX}"""
        % (str(N1), str(N1), str(N1), str(N1 - 99), str(N1 - 99), str(3 * (N1 - 99)),
           str(3 * (N1 - 99)), str(ans_a),
           str(M), str(M), str(M - 189), str(M - 189), str(N2 - 99), str(N2 - 99), str(N2))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
