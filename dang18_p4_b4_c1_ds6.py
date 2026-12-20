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

def bt_dang18_p4_b4_c1_ds6(self):
    p_sach = random.randint(145, 195)
    p_cap = random.randint(215, 295)
    p_but = random.randint(45, 85)
    p_vo = random.randint(65, 105)
    tong_gia = p_sach + p_cap + p_but + p_vo
    tien_co = tong_gia - random.randint(55, 120)
    thieu = tong_gia - tien_co

    noidungcauhoi = (
        """Chuẩn bị năm học mới, Lan dự định mua bốn món đồ dùng học tập với bảng giá như sau:
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Mặt hàng} & \\textbf{Giá tiền (nghìn đồng)} \\\\
\\hline
Bộ sách giáo khoa & $%s$ \\\\
\\hline
Cặp sách & $%s$ \\\\
\\hline
Hộp bút & $%s$ \\\\
\\hline
Chục quyển vở & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{enumEX}[a)]{1}
\\item Tính tổng số tiền Lan cần để mua đủ cả bốn mặt hàng trên (tính hợp lí nếu có thể).
\\item Hiện tại Lan đã tiết kiệm được $%s$ nghìn đồng. Hỏi Lan còn thiếu bao nhiêu nghìn đồng nữa mới đủ tiền mua cả bốn mặt hàng trên?
\\end{enumEX}"""
        % (p_sach, p_cap, p_but, p_vo, tien_co)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Tổng số tiền Lan cần có là:\\\\
$%s + %s + %s + %s = (%s + %s) + (%s + %s) = %s + %s = %s$ (nghìn đồng).
\\item Vì $%s < %s$ nên số tiền Lan còn thiếu là:\\\\
$%s - %s = %s$ (nghìn đồng).
\\end{enumEX}"""
        % (
            p_sach, p_cap, p_but, p_vo,
            p_sach, p_but, p_cap, p_vo,
            p_sach + p_but, p_cap + p_vo, tong_gia,
            tien_co, tong_gia, tong_gia, tien_co, thieu,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
