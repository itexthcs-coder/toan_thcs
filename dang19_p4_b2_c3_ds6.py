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

def bt_dang19_p4_b2_c3_ds6(self):
    p1 = random.randint(15, 35)
    p2 = random.randint(10, 28)
    while p2 == p1:
        p2 = random.randint(10, 28)
    m3 = random.randint(18, 42)
    m4 = random.randint(8, 22)
    while m3 == m4:
        m4 = random.randint(8, 22)
    # 6 months: T1: +p1, T2: -p2, T3: +m3, T4: -p1 (opposite to T1!), T5: +p2 (opposite to T2!), T6: -m4
    vals = [p1, -p2, m3, -p1, p2, -m4]
    total_profit = m3 - m4
    max_v = max(vals)
    min_v = min(vals)
    diff_mm = max_v - min_v

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Tháng} & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ \\\\\n"
        "\\hline\n"
        "\\textbf{Lợi nhuận (triệu đồng)} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % tuple(vals)
    )

    noidungcauhoi = (
        "Kết quả kinh doanh của một cửa hàng trong $6$ tháng đầu năm được thống kê bằng số nguyên (số dương biểu thị số tiền lãi, số âm biểu thị số tiền lỗ, đơn vị: triệu đồng) như bảng sau:\n"
        + tbl +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy tính tổng lợi nhuận của cửa hàng sau $6$ tháng một cách hợp lí và cho biết cửa hàng lãi hay lỗ bao nhiêu triệu đồng.\n"
        "\\item Tính độ chênh lệch lợi nhuận giữa tháng kinh doanh hiệu quả nhất và tháng kinh doanh kém nhất trong $6$ tháng trên.\n"
        "\\end{enumEX}"
    )

    status = "lãi $%s$ triệu đồng" % total_profit if total_profit > 0 else "lỗ $%s$ triệu đồng" % (-total_profit)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tổng lợi nhuận sau $6$ tháng là:\\\\"
        "$S = %s + (%s) + %s + (%s) + %s + (%s)$.\\\\"
        "Áp dụng tính chất giao hoán và kết hợp ghép các cặp số đối nhau:\\\\"
        "$S = [%s + (%s)] + [(%s) + %s] + [%s + (%s)] = 0 + 0 + %s = %s$ (triệu đồng).\\\\"
        "Vậy sau $6$ tháng, cửa hàng %s.\n"
        "\\item Trong $6$ tháng, lợi nhuận cao nhất là $%s$ triệu đồng và thấp nhất là $%s$ triệu đồng.\\\\"
        "Độ chênh lệch lợi nhuận giữa hai tháng này là:\\\\"
        "$%s - (%s) = %s + %s = %s$ (triệu đồng).\n"
        "\\end{enumEX}"
        % (p1, -p2, m3, -p1, p2, -m4,
           p1, -p1, -p2, p2, m3, -m4, total_profit, total_profit,
           status,
           max_v, min_v,
           max_v, min_v, max_v, -min_v, diff_mm)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
