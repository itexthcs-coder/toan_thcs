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

def bt_dang17_p4_b2_c3_ds6(self):
    t_5h = -random.randint(4, 9)
    up_noon = random.randint(8, 13)
    t_12h = t_5h + up_noon
    down_eve = random.randint(6, 10)
    t_18h = t_12h - down_eve
    down_night = random.randint(4, 7)
    t_23h = t_18h - down_night

    t_max = max(t_5h, t_12h, t_18h, t_23h)
    t_min = min(t_5h, t_12h, t_18h, t_23h)
    diff_max_min = t_max - t_min
    net_change = t_23h - t_5h

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Khoảng thời gian} & $5\\text{ giờ} \\to 12\\text{ giờ}$ & $12\\text{ giờ} \\to 18\\text{ giờ}$ & $18\\text{ giờ} \\to 23\\text{ giờ}$ \\\\\n"
        "\\hline\n"
        "\\textbf{Sự thay đổi nhiệt độ} & Tăng $%s^\\circ\\text{C}$ & Giảm $%s^\\circ\\text{C}$ & Giảm $%s^\\circ\\text{C}$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (up_noon, down_eve, down_night)
    )

    noidungcauhoi = (
        ("Vào một ngày mùa đông tại đỉnh núi cao, nhiệt độ lúc $5$ giờ sáng đo được là $%s^\\circ\\text{C}$. Trong ngày, sự thay đổi nhiệt độ qua các khoảng thời gian được ghi lại như bảng sau:\n"
        + tbl +
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy tính nhiệt độ tại các thời điểm $12\\text{ giờ}$, $18\\text{ giờ}$ và $23\\text{ giờ}$ trong ngày hôm đó.\n"
        "\\item Tìm độ chênh lệch nhiệt độ giữa thời điểm nóng nhất và thời điểm lạnh nhất trong $4$ mốc giờ trên, đồng thời cho biết từ $5\\text{ giờ}$ đến $23\\text{ giờ}$ nhiệt độ đã tăng hay giảm bao nhiêu độ C?\n"
        "\\end{enumEX}")
        % t_5h
    )

    net_desc = ("tăng $%s^\\circ\\text{C}$" % net_change) if net_change > 0 else ("giảm $%s^\\circ\\text{C}$" % (-net_change) if net_change < 0 else "không đổi ($0^\\circ\\text{C}$)")
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính nhiệt độ tại từng thời điểm:\\\\"
        "- Lúc $12\\text{ giờ}$: $(%s) + %s = %s\\, (^\\circ\\text{C})$.\\\\"
        "- Lúc $18\\text{ giờ}$: $%s - %s = %s\\, (^\\circ\\text{C})$.\\\\"
        "- Lúc $23\\text{ giờ}$: $%s - %s = %s\\, (^\\circ\\text{C})$.\n"
        "\\item Trong bốn mốc nhiệt độ $%s^\\circ\\text{C}$; $%s^\\circ\\text{C}$; $%s^\\circ\\text{C}$; $%s^\\circ\\text{C}$, nhiệt độ cao nhất là $%s^\\circ\\text{C}$ và thấp nhất là $%s^\\circ\\text{C}$.\\\\"
        "Độ chênh lệch giữa thời điểm nóng nhất và lạnh nhất là: $%s - %s = %s\\, (^\\circ\\text{C})$.\\\\"
        "Hiệu nhiệt độ từ $5\\text{ giờ}$ đến $23\\text{ giờ}$ là: $%s - (%s) = %s\\, (^\\circ\\text{C})$, tức là nhiệt độ %s.\n"
        "\\end{enumEX}"
        % (t_5h, up_noon, t_12h,
           t_12h, down_eve, t_18h,
           fmt_p(t_18h), down_night, t_23h,
           t_5h, t_12h, t_18h, t_23h, t_max, t_min,
           t_max, fmt_p(t_min), diff_max_min,
           fmt_p(t_23h), t_5h, net_change, net_desc)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
