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

def bt_dang19_p4_b4_c1_ds6(self):
    dai = random.randint(24, 40)
    rong = random.randint(14, dai - 6)
    cong1 = random.choice([3, 4])
    cong2 = random.choice([2, 3])
    chu_vi = 2 * (dai + rong)
    rao = chu_vi - (cong1 + cong2)
    cuon = rao + random.randint(8, 18)
    du = cuon - rao

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0)--(1.6,0) (3.0,0)--(5.2,0)--(5.2,3)--(3.6,3) (2.4,3)--(0,3)--(0,0);
\\draw[dashed, line width=0.8pt] (1.6,0)--(3.0,0) (2.4,3)--(3.6,3);
\\node[below] at (2.3,0) {Cổng chính $%s\\text{ m}$};
\\node[above] at (3.0,3) {Cổng phụ $%s\\text{ m}$};
\\node[left] at (0,1.5) {$%s\\text{ m}$};
\\node[right] at (5.2,1.5) {Dài $%s\\text{ m}$};
\\end{tikzpicture}
\\end{center}""" % (str(cong1), str(cong2), str(rong), str(dai))

    noidungcauhoi = (
        """Một khu vườn hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$. Người ta làm hàng rào xung quanh khu vườn nhưng chừa lại một cổng chính rộng $%s\\text{ m}$ và một cổng phụ rộng $%s\\text{ m}$ như hình vẽ minh họa: %s
\\begin{enumEX}[a)]{1}
\\item Tính chiều dài phần hàng rào cần làm bằng cách sử dụng quy tắc trừ một tổng.
\\item Nếu chuẩn bị sẵn $%s\\text{ m}$ lưới rào thì có đủ rào hết phần hàng rào trên không? Nếu đủ thì còn thừa bao nhiêu mét lưới?
\\end{enumEX}"""
        % (dai, rong, cong1, cong2, tikz, cuon)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Chu vi khu vườn hình chữ nhật là: $2 \\cdot (%s + %s) = %s\\text{ (m)}$.\\\\
Chiều dài hàng rào cần làm sau khi trừ hai cổng là:\\\\
$%s - (%s + %s) = %s - %s = %s\\text{ (m)}$.
\\item Vì $%s > %s$ nên số lưới chuẩn bị là đủ để rào và còn thừa:\\\\
$%s - %s = %s\\text{ (m)}$.
\\end{enumEX}"""
        % (dai, rong, chu_vi, chu_vi, cong1, cong2, chu_vi, cong1 + cong2, rao, cuon, rao, cuon, rao, du)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
