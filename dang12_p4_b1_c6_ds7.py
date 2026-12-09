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

def bt_dang12_p4_b1_c6_ds7(self):
    # Dạng 12: Bài toán thêm bớt cùng một số vào tử và mẫu của tỉ số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            p = random.choice([2, 3, 4, 5])
            q = random.choice([3, 4, 5, 7, 8])
            if math.gcd(p, q) == 1 and p < q:
                k = random.choice([3, 4, 5, 6])
                x_val = random.choice([i for i in range(-12, 15) if i not in [0, 1, -1]])
                tu = p * k - x_val
                mau = q * k - x_val
                if tu > 0 and mau > 0 and math.gcd(tu, mau) == 1:
                    break
                    
        # (tu + x) / (mau + x) = p / q
        loai = 'thêm vào' if x_val > 0 else 'bớt đi'
        gia_tri_abs = abs(x_val)

        noidungcauhoi = ('''Cho tỉ số $\\frac{%s}{%s}$. Hỏi phải cùng thêm vào cả số bị chia (tử số) và số chia (mẫu số) của tỉ số đó một số nguyên $x$ bằng bao nhiêu để được một tỉ số mới có giá trị bằng $\\frac{%s}{%s}$?'''
                         % (tu, mau, p, q))

        loigiai = ('''Gọi số nguyên cần tìm là $x$ ($x \\neq -%s$).\\*
Khi cùng thêm $x$ vào tử số và mẫu số của tỉ số $\\frac{%s}{%s}$, ta được tỉ số mới là $\\frac{%s + x}{%s + x}$.\\*
Theo đề bài, ta lập được tỉ lệ thức:\\*
$$\\frac{%s + x}{%s + x} = \\frac{%s}{%s}$$\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta có:\\*
$(%s + x) \\cdot %s = (%s + x) \\cdot %s$\\*
$%s + %sx = %s + %sx$\\*
$%sx - %sx = %s - %s$\\*
$%sx = %s$\\*
$x = %s$ (thỏa mãn điều kiện $x \\neq -%s$).\\*
Vậy số nguyên cần tìm là $x = %s$.'''
                   % (mau,
                      tu, mau, tu, mau,
                      tu, mau, p, q,
                      tu, q, mau, p,
                      tu * q, q, mau * p, p,
                      q, p, mau * p, tu * q,
                      q - p, mau * p - tu * q,
                      x_val, mau, x_val))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
