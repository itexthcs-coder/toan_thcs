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

def bt_dang6_p4_b2_c10_hh7(self):
    # Hình thang cân đáy nhỏ x, đáy lớn k*x, đường cao thang h_th, cạnh bên c_ben
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    dx, h_th, c_ben = random.choice(triples)
    # đáy lớn - đáy nhỏ = 2*dx => x*(k - 1) = 2*dx
    k = random.choice([2, 3])
    if (2 * dx) % (k - 1) != 0:
        k = 2
    b_nho = (2 * dx) // (k - 1)
    a_lon = k * b_nho
    H = random.randint(8, 16)
    chu_vi = a_lon + b_nho + 2 * c_ben
    tong_12 = 2 * chu_vi + 4 * H
    sxq = chu_vi * H
    s_day = Fraction((a_lon + b_nho) * h_th, 2)
    v = s_day * H

    noidungcauhoi = (
        """Một hình lăng trụ đứng tứ giác có chiều cao $H = %s\\text{ cm}$, đáy là hình thang cân có đáy lớn gấp $%s$ lần đáy nhỏ, hai cạnh bên của hình thang đều bằng $%s\\text{ cm}$ và đường cao của hình thang là $%s\\text{ cm}$. Biết tổng độ dài tất cả $12$ cạnh của hình lăng trụ đứng bằng $%s\\text{ cm}$.
\\begin{enumEX}[a)]{1}
\\item Tìm độ dài đáy nhỏ và đáy lớn của hình thang đáy.
\\item Tính diện tích xung quanh và thể tích của hình lăng trụ đứng tứ giác đó.
\\end{enumEX}"""
        % (str(H), str(k), str(c_ben), str(h_th), str(tong_12))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Hình lăng trụ đứng tứ giác có $4$ cạnh bên bằng nhau và cùng bằng $H = %s\\text{ cm}$.\\\\
Tổng độ dài $4$ cạnh bên là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\
Tổng chu vi của hai mặt đáy là: $%s - %s = %s\\text{ (cm)}$.\\\\
Chu vi một mặt đáy hình thang cân là: $C = %s : 2 = %s\\text{ (cm)}$.\\\\
Gọi độ dài đáy nhỏ của hình thang cân là $x\\text{ (cm)}$ ($x > 0$), khi đó đáy lớn là $%sx\\text{ (cm)}$.\\\\
Ta có chu vi đáy là: $x + %sx + 2 \\cdot %s = %s \\Rightarrow %sx + %s = %s \\Rightarrow %sx = %s \\Rightarrow x = %s\\text{ (cm)}$.\\\\
Vậy đáy nhỏ bằng $%s\\text{ cm}$ và đáy lớn bằng $%s \\cdot %s = %s\\text{ cm}$.
\\item Diện tích xung quanh của hình lăng trụ đứng là:\\\\
$S_{\\text{xq}} = C \\cdot H = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích một mặt đáy hình thang cân là:\\\\
$S_{\\text{đáy}} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình lăng trụ đứng là:\\\\
$V = S_{\\text{đáy}} \\cdot H = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(H), str(H), str(4 * H),
           str(tong_12), str(4 * H), str(2 * chu_vi),
           str(2 * chu_vi), str(chu_vi),
           str(k), str(k), str(c_ben), str(chu_vi),
           str(k + 1), str(2 * c_ben), str(chu_vi),
           str(k + 1), str(chu_vi - 2 * c_ben), str(b_nho),
           str(b_nho), str(k), str(b_nho), str(a_lon),
           str(chu_vi), str(H), str(sxq),
           str(a_lon), str(b_nho), str(h_th), fmt_num(s_day),
           fmt_num(s_day), str(H), fmt_num(v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
