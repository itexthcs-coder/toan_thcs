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

def bt_dang20_p4_b2_c3_ds6(self):
    h0 = -random.randint(15, 45)
    c1 = random.randint(25, 55)
    c2 = random.randint(15, 40)
    c3 = -random.randint(20, 50)
    c4 = random.randint(18, 42)
    net_4 = c1 + c2 + c3 + c4
    h4 = h0 + net_4
    h_safe = -random.randint(10, 30)
    adj = h_safe - h4

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Ngày} & Ngày $1$ & Ngày $2$ & Ngày $3$ & Ngày $4$ \\\\\n"
        "\\hline\n"
        "\\textbf{Biến động (cm)} & $+%s$ & $+%s$ & $%s$ & $+%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (c1, c2, c3, c4)
    )

    noidungcauhoi = (
        ("Mực nước tại một hồ chứa thủy lợi được đo so với mực nước dâng bình thường (quy ước là $0\\text{ cm}$). Ban đầu mực nước ở mức $%s\\text{ cm}$. Trong $4$ ngày liên tiếp, sự biến động mực nước hằng ngày được ghi lại như bảng sau (số dương là nước dâng lên, số âm là nước hạ xuống):\n"
        + tbl +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tổng biến động mực nước sau $4$ ngày và xác định mực nước của hồ vào cuối ngày thứ $4$.\n"
        "\\item Để đưa mực nước về mức an toàn $%s\\text{ cm}$ vào ngày thứ $5$, hồ cần nước dâng thêm hay hạ bớt bao nhiêu xentimét?\n"
        "\\end{enumEX}")
        % (h0, h_safe)
    )

    adj_desc = "dâng thêm $%s\\text{ cm}$" % adj if adj > 0 else ("hạ bớt $%s\\text{ cm}$" % (-adj) if adj < 0 else "giữ nguyên ($0\\text{ cm}$)")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tổng biến động mực nước sau $4$ ngày là:\\\\"
        "$%s + %s + (%s) + %s = %s\\text{ (cm)}$.\\\\"
        "Mực nước của hồ vào cuối ngày thứ $4$ là:\\\\"
        "$(%s) + %s = %s\\text{ (cm)}$.\n"
        "\\item Hiệu giữa mực nước an toàn và mực nước cuối ngày thứ $4$ là:\\\\"
        "$%s - %s = %s + %s = %s\\text{ (cm)}$.\\\\"
        "Vậy vào ngày thứ $5$, hồ cần %s.\n"
        "\\end{enumEX}"
        % (c1, c2, c3, c4, net_4,
           h0, fmt_p(net_4), h4,
           h_safe, fmt_p(h4), h_safe, fmt_p(-h4), adj, adj_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
