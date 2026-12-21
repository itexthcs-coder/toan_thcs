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

def bt_dang19_p4_b6_c1_ds6(self):
    a = random.randint(5, 9)
    b = random.randint(2, a - 2)
    dt_lon = 6 * (a ** 2)
    tt_lon = a ** 3
    tt_nho = b ** 3
    tt_tong = tt_lon + tt_nho
    # Surface area of stacked cubes: 6*a^2 + 4*b^2 (top of small covers bottom of small on top of big)
    dt_son = 6 * (a ** 2) + 4 * (b ** 2)

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt] (0,0)--(3,0)--(3,3)--(0,3)--cycle;
\\draw[line width=1pt] (0,3)--(0.9,3.7)--(3.9,3.7)--(3,3) (3.9,3.7)--(3.9,0.7)--(3,0);
\\draw[line width=1pt, dashed] (0,0)--(0.9,0.7)--(3.9,0.7) (0.9,0.7)--(0.9,3.7);
\\draw[line width=1pt, fill=white] (1.1,3.3)--(2.4,3.3)--(2.4,4.6)--(1.1,4.6)--cycle;
\\draw[line width=1pt] (1.1,4.6)--(1.5,4.9)--(2.8,4.9)--(2.4,4.6) (2.8,4.9)--(2.8,3.6)--(2.4,3.3);
\\node[below] at (1.5,0) {$%s\\text{ cm}$};
\\node[left] at (1.1,3.95) {$%s\\text{ cm}$};
\\end{tikzpicture}
\\end{center}""" % (str(a), str(b))

    noidungcauhoi = (
        """Người ta xếp chồng một khối gỗ lập phương nhỏ có cạnh $%s\\text{ cm}$ lên trên mặt trên của một khối gỗ lập phương lớn có cạnh $%s\\text{ cm}$ như hình vẽ minh họa: %s
\\begin{enumEX}[a)]{1}
\\item Tính tổng thể tích của cả hai khối gỗ đó (dùng lũy thừa bậc ba).
\\item Người thợ sơn toàn bộ các mặt ngoài nhìn thấy (gồm cả mặt đáy dưới cùng của khối lớn, không sơn phần tiếp xúc bị che khuất giữa hai khối). Tính tổng diện tích cần sơn theo đơn vị $\\text{cm}^2$.
\\end{enumEX}"""
        % (b, a, tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thể tích khối lập phương lớn là: $%s^3 = %s\\text{ (cm}^3\\text{)}$.\\\\
Thể tích khối lập phương nhỏ là: $%s^3 = %s\\text{ (cm}^3\\text{)}$.\\\\
Tổng thể tích hai khối gỗ là: $%s + %s = %s\\text{ (cm}^3\\text{)}$.
\\item Diện tích $6$ mặt của khối lập phương lớn là $6 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\
Khi đặt khối nhỏ lên mặt trên khối lớn, diện tích bị che khuất ở mặt trên khối lớn đúng bằng diện tích một mặt của khối nhỏ ($%s^2$), bù lại khối nhỏ lộ ra $5$ mặt ($5 \\cdot %s^2$). Vậy phần diện tích lộ thêm là $4$ mặt bên của khối nhỏ ($4 \\cdot %s^2 = %s\\text{ cm}^2$).\\\\
Tổng diện tích cần sơn là: $%s + %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}"""
        % (
            a, tt_lon, b, tt_nho, tt_lon, tt_nho, fmt_int_space(tt_tong),
            a, dt_lon, b, b, b, 4 * (b ** 2),
            dt_lon, 4 * (b ** 2), dt_son,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
