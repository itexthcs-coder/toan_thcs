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
def bt_dang17_p4_b3_c1_ds6(self):
    kmA = random.randint(12, 30)
    even_gap = random.choice([12, 16, 20, 24])
    kmB = kmA + even_gap
    kmC = kmB + random.randint(15, 35)
    kmM = (kmA + kmB) // 2
    dist_MC = kmC - kmM

    tikz = """\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0)--(8,0);
\\draw[line width=1pt] (0,-0.12)--(0,0.12);
\\fill (0,0) circle (1pt) node[above=4pt] {$O$} node[below=4pt] {$0$};
\\fill (2.2,0) circle (1.5pt) node[above=4pt] {$A$} node[below=4pt] {$%s$};
\\fill (4.8,0) circle (1.5pt) node[above=4pt] {$B$} node[below=4pt] {$%s$};
\\fill (7.0,0) circle (1.5pt) node[above=4pt] {$C$} node[below=4pt] {$%s$};
\\end{tikzpicture}
\\end{center}""" % (str(kmA), str(kmB), str(kmC))

    noidungcauhoi = (
        """Trên một tuyến đường thẳng từ điểm xuất phát $O$ (km $0$), người ta đặt ba trạm dừng chân tại các cột mốc ghi số lần lượt là $A$ (km $%s$), $B$ (km $%s$) và $C$ (km $%s$) như minh họa dưới đây (đơn vị: km): %s
\\begin{enumEX}[a)]{1}
\\item So sánh khoảng cách từ điểm xuất phát $O$ đến ba trạm $A, B, C$ và cho biết trạm nào nằm giữa hai trạm còn lại.
\\item Người ta dự định đặt một biển chỉ dẫn $M$ nằm chính giữa (cách đều) hai trạm $A$ và $B$. Hỏi biển chỉ dẫn $M$ được đặt ở cột mốc số bao nhiêu và cách trạm $C$ bao nhiêu ki-lô-mét?
\\end{enumEX}"""
        % (str(kmA), str(kmB), str(kmC), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Khoảng cách từ điểm xuất phát $O$ đến các trạm $A, B, C$ lần lượt là $%s\\text{ km}$, $%s\\text{ km}$ và $%s\\text{ km}$.\\
Vì $%s < %s < %s$ nên trạm $A$ gần điểm xuất phát $O$ nhất, trạm $C$ xa $O$ nhất và trạm $B$ nằm giữa hai trạm $A$ và $C$.
\\item Vì $M$ nằm chính giữa hai trạm $A$ và $B$ nên số ghi trên cột mốc $M$ là trung bình cộng của hai mốc $A$ và $B$:\\
$\\dfrac{%s + %s}{2} = %s$ (tức km $%s$).\\
Khoảng cách từ biển chỉ dẫn $M$ đến trạm $C$ là:\\
$%s - %s = %s\\text{ (km)}$.
\\end{enumEX}"""
        % (
            str(kmA), str(kmB), str(kmC),
            str(kmA), str(kmB), str(kmC),
            str(kmA), str(kmB), str(kmM), str(kmM),
            str(kmC), str(kmM), str(dist_MC),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
