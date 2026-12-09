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
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang10_p4_b1_c6_ds7(self):
    # Dạng 10: Chứng minh tính chất đặc biệt của 4 số lập thành tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        noidungcauhoi = ('''Cho bốn số thực khác $0$ là $a, b, c, d$ thỏa mãn đồng thời tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d}$ và đẳng thức $a + d = b + c$. Chứng minh rằng trong bốn số đó, luôn tồn tại ít nhất hai số bằng nhau (cụ thể là $a = b$ hoặc $a = c$).''')

        loigiai = ('''Từ tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d}$, áp dụng tính chất cơ bản của tỉ lệ thức ta có:\\*
$ad = bc$ \\quad (1).\\*
Theo giả thiết, ta lại có: $a + d = b + c \\Rightarrow d = b + c - a$ \\quad (2).\\*
Thay (2) vào (1), ta được:\\*
$a(b + c - a) = bc$\\*
$ab + ac - a^2 = bc$\\*
$ab - a^2 + ac - bc = 0$\\*
$a(b - a) - c(b - a) = 0$\\*
$(b - a)(a - c) = 0$.\\*
Từ tích trên bằng $0$, ta suy ra $b - a = 0$ hoặc $a - c = 0$, tức là $a = b$ hoặc $a = c$.\\*
Vậy trong bốn số đã cho luôn có ít nhất hai số bằng nhau (điều phải chứng minh).''')

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
