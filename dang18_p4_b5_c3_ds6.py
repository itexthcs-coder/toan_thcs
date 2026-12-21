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

def bt_dang18_p4_b5_c3_ds6(self):
    h1 = random.randint(40, 80)
    t1 = random.choice([4, 5, 6])
    v1 = random.randint(12, 22)
    h2 = h1 + t1 * v1
    t2 = random.choice([3, 4, 5])
    v2 = random.randint(8, 16)
    h3 = h2 - t2 * v2
    # Also ensure h3 is divisible by v2 for exact part b!
    while h3 % v2 != 0 or h3 <= 0:
        h1 += 1
        h2 = h1 + t1 * v1
        h3 = h2 - t2 * v2
    t_surface = h3 // v2

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt, ->] (0,-2.5)--(0,0.7) node[above] {Độ cao (m)};\n"
        "\\draw[line width=1pt, dashed] (-1.8,0)--(1.8,0);\n"
        "\\fill (0,0) circle (1pt) node[right] {Mực nước biển ($0$)};\n"
        "\\fill (0,-0.7) circle (1pt) node[left] {$A$ ($-%s\\text{ m}$)};\n"
        "\\fill (0,-2.0) circle (1pt) node[left] {$B$ ($-%s\\text{ m}$)};\n"
        "\\fill (0,-1.2) circle (1pt) node[right] {$C$ ($-%s\\text{ m}$)};\n"
        "\\draw[line width=1pt, ->] (-0.2,-0.7)--(-0.2,-2.0);\n"
        "\\draw[line width=1pt, ->] (0.2,-2.0)--(0.2,-1.2);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (h1, h2, h3)
    )
    noidungcauhoi = (
        "Quy ước mực nước biển có độ cao $0\\text{ m}$. Một tàu ngầm lặn từ vị trí $A$ ($-%s\\text{ m}$) xuống vị trí $B$ ($-%s\\text{ m}$) trong $%s$ phút, sau đó nổi từ $B$ lên vị trí $C$ ($-%s\\text{ m}$) trong $%s$ phút (như hình vẽ).\n"
        % (h1, h2, t1, h3, t2) + tikz + "\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Áp dụng phép chia số nguyên để tính tốc độ thay đổi độ cao trung bình mỗi phút của tàu ngầm trong giai đoạn từ $A$ đến $B$ và trong giai đoạn từ $B$ đến $C$.\n"
        "\\item Nếu tiếp tục giữ nguyên tốc độ nổi lên như từ $B$ đến $C$, sau bao nhiêu phút nữa tàu ngầm sẽ nổi từ $C$ lên tới mực nước biển ($0\\text{ m}$)?\n"
        "\\end{enumEX}"
    )

    delta1 = -h2 - (-h1)
    delta2 = -h3 - (-h2)
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính tốc độ thay đổi độ cao trung bình mỗi phút ở mỗi giai đoạn:\\\\"
        "- Từ $A$ đến $B$: độ cao thay đổi là $(-%s) - (-%s) = %s\\text{ (m)}$. Tốc độ trung bình mỗi phút là: $(%s) : %s = -%s\\text{ (m/phút)}$.\\\\"
        "- Từ $B$ đến $C$: độ cao thay đổi là $(-%s) - (-%s) = +%s\\text{ (m)}$. Tốc độ trung bình mỗi phút là: $%s : %s = %s\\text{ (m/phút)}$.\n"
        "\\item Từ độ cao $-%s\\text{ m}$ lên tới mực nước biển ($0\\text{ m}$) cần thay đổi $0 - (-%s) = %s\\text{ (m)}$.\\\\"
        "Thời gian tàu cần để nổi lên tới mực nước biển là: $%s : %s = %s$ (phút)."
        "\n\\end{enumEX}"
        % (h2, h1, delta1, delta1, t1, v1,
           h3, h2, delta2, delta2, t2, v2,
           h3, h3, h3, h3, v2, t_surface)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
