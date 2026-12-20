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
def bt_dang20_p4_b3_c1_ds6(self):
    h2 = random.randint(118, 122)
    h1 = h2 + random.randint(16, 20)
    h3 = h2 + 4
    h4 = h1 + random.randint(4, 7)

    b_vals = [h2 - 5, h2, h2 + 6, h1, h4 + 3]
    friends = [("Lan", b_vals[0]), ("Minh", b_vals[1]), ("Nam", b_vals[2]), ("Oanh", b_vals[3]), ("Phúc", b_vals[4])]
    f_desc = ", ".join(["%s ($%s\\text{ cm}$)" % (n, h) for n, h in friends])

    thieu_nhi = [n for n, h in friends if h <= h2]
    mao_hiem = [n for n, h in friends if h >= h1]
    both_vals = list(range(h1, h4 + 1))
    both_str = "; ".join(str(v) for v in both_vals)

    noidungcauhoi = (
        """Một khu vui chơi quy định chiều cao $h$ (đơn vị: $\\text{cm}$, là số tự nhiên) cho từng khu vực như sau: Khu Thiếu nhi dành cho khách có $h \\le %s$; Khu Mạo hiểm dành cho khách có $h \\ge %s$; Khu Trải nghiệm chung dành cho khách có $%s \\le h \\le %s$. Xét nhóm năm bạn: %s.
\\begin{enumEX}[a)]{1}
\\item Trong năm bạn trên, những bạn nào đủ điều kiện vào Khu Thiếu nhi? Những bạn nào đủ điều kiện vào Khu Mạo hiểm? Giải thích vì sao không ai có thể vừa vào được Khu Thiếu nhi vừa vào được Khu Mạo hiểm.
\\item Viết tập hợp $K$ gồm các số đo chiều cao tự nhiên (theo $\\text{cm}$) thỏa mãn đồng thời điều kiện của Khu Trải nghiệm chung và Khu Mạo hiểm, rồi cho biết tập hợp $K$ có bao nhiêu phần tử.
\\end{enumEX}"""
        % (str(h2), str(h1), str(h3), str(h4), f_desc)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item So sánh chiều cao từng bạn với các ngưỡng quy định:\\
- Điều kiện Khu Thiếu nhi là $h \\le %s$, có bạn %s thỏa mãn ($%s \\le %s$ và $%s \\le %s$).\\
- Điều kiện Khu Mạo hiểm là $h \\ge %s$, có bạn %s thỏa mãn ($%s \\ge %s$ và $%s \\ge %s$).\\
Không ai có thể thỏa mãn đồng thời $h \\le %s$ và $h \\ge %s$ vì $%s < %s$: nếu $h \\le %s$ thì theo tính chất bắc cầu $h < %s$ nên không thể lớn hơn hoặc bằng $%s$.
\\item Một chiều cao $h \\in \\mathbb{N}$ thỏa mãn đồng thời $%s \\le h \\le %s$ và $h \\ge %s$ khi và chỉ khi $%s \\le h \\le %s$.\\
Vậy $K = \\{%s\\}$.\\
Số phần tử của tập hợp $K$ là: $%s - %s + 1 = %s$ (phần tử).
\\end{enumEX}"""
        % (
            str(h2), " và ".join(thieu_nhi), str(b_vals[0]), str(h2), str(b_vals[1]), str(h2),
            str(h1), " và ".join(mao_hiem), str(b_vals[3]), str(h1), str(b_vals[4]), str(h1),
            str(h2), str(h1), str(h2), str(h1), str(h2), str(h1), str(h1),
            str(h3), str(h4), str(h1), str(h1), str(h4),
            both_str, str(h4), str(h1), str(len(both_vals)),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
