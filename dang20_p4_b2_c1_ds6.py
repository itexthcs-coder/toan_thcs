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

def bt_dang20_p4_b2_c1_ds6(self):
    # 3 vùng: số liệu hàng triệu (có chữ số hàng nghìn gọn để cộng bằng tay dễ dàng, có chữ số 0 ở lớp nghìn/triệu)
    v1 = random.choice([1205000, 1408000, 1506000])
    v2 = random.choice([2304000, 2102000, 2403000])
    v3 = random.choice([3040000, 3020000, 3050000])
    tong = v1 + v2 + v3
    # Phân tích tổng dạng chữ số: ví dụ 1205000 + 2304000 + 3040000 = 6 549 000
    s_tong = str(tong)
    tr_d = tong // 1000000
    tr_ng = (tong % 1000000) // 100000
    ch_ng = (tong % 100000) // 10000
    ng_d = (tong % 10000) // 1000

    noidungcauhoi = (
        """Bảng dưới đây ghi lại sản lượng lúa (đơn vị: tấn) thu hoạch trong năm của ba vùng nông nghiệp:
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Vùng} & \\textbf{Sản lượng (tấn)} \\\\
\\hline
Vùng A & $%s$ \\\\
\\hline
Vùng B & $%s$ \\\\
\\hline
Vùng C & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{enumEX}[a)]{1}
\\item Cho biết chữ số ở hàng triệu và giá trị của chữ số đó trong sản lượng của mỗi vùng A, B, C.
\\item Tính tổng sản lượng lúa của cả ba vùng (viết tách riêng từng lớp) và biểu diễn tổng sản lượng đó thành tổng giá trị các chữ số của nó.
\\end{enumEX}"""
        % (fmt_int_space(v1), fmt_int_space(v2), fmt_int_space(v3))
    )

    c_v1 = v1 // 1000000
    c_v2 = v2 // 1000000
    c_v3 = v3 // 1000000

    # Xây dựng biểu diễn tổng giá trị các chữ số khác 0 của tong
    parts = []
    if tr_d:
        parts.append('(%s \\cdot 1\\,000\\,000)' % tr_d)
    if tr_ng:
        parts.append('(%s \\cdot 100\\,000)' % tr_ng)
    if ch_ng:
        parts.append('(%s \\cdot 10\\,000)' % ch_ng)
    if ng_d:
        parts.append('(%s \\cdot 1\\,000)' % ng_d)
    expr_tong = ' + '.join(parts)

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Xác định chữ số hàng triệu và giá trị của nó ở từng vùng:
\\begin{itemize}
\\item Vùng A ($%s$): chữ số hàng triệu là $%s$, giá trị là $%s$.
\\item Vùng B ($%s$): chữ số hàng triệu là $%s$, giá trị là $%s$.
\\item Vùng C ($%s$): chữ số hàng triệu là $%s$, giá trị là $%s$.
\\end{itemize}
\\item Tổng sản lượng lúa của cả ba vùng là:\\\\
$%s + %s + %s = %s$ (tấn).\\\\
Biểu diễn tổng sản lượng đó thành tổng giá trị các chữ số:\\\\
$%s = %s$.
\\end{enumEX}"""
        % (fmt_int_space(v1), str(c_v1), fmt_int_space(c_v1 * 1000000),
           fmt_int_space(v2), str(c_v2), fmt_int_space(c_v2 * 1000000),
           fmt_int_space(v3), str(c_v3), fmt_int_space(c_v3 * 1000000),
           fmt_int_space(v1), fmt_int_space(v2), fmt_int_space(v3), fmt_int_space(tong),
           fmt_int_space(tong), expr_tong)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
