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

def bt_dang17_p4_b1_c6_ds7(self):
    # Dạng 17: Ứng dụng trong Hóa học & Pha chế dung dịch
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mau1 = random.choice([5, 8, 10])
        mau2 = mau1 + random.choice([2, 4, 5])
        k = random.choice([40, 50, 60, 80])
        
        dd_ban_dau = mau1 * k
        duong = k # Vì tỉ số là 1 / mau1
        dd_luc_sau = mau2 * k
        nuoc_them = dd_luc_sau - dd_ban_dau

        noidungcauhoi = ('''Một bình chứa $%s\\text{ g}$ dung dịch nước đường trong đó tỉ số giữa khối lượng đường nguyên chất và khối lượng dung dịch là $\\frac{1}{%s}$. Người ta đổ thêm vào bình một lượng nước tinh khiết thì thu được dung dịch mới có tỉ số giữa khối lượng đường nguyên chất và khối lượng dung dịch là $\\frac{1}{%s}$. Tính khối lượng nước tinh khiết đã đổ thêm.'''
                         % (dd_ban_dau, mau1, mau2))

        loigiai = ('''Gọi khối lượng đường nguyên chất có trong bình là $m$ ($\\text{g}$, $m > 0$).\\*
Ban đầu, tỉ số giữa khối lượng đường và khối lượng dung dịch là $\\frac{1}{%s}$, nên ta có tỉ lệ thức:\\*
$$\\frac{m}{%s} = \\frac{1}{%s} \\Rightarrow m = \\frac{%s \\cdot 1}{%s} = %s\\text{ (g)}$$\\*
Khi đổ thêm $x$ ($\\text{g}$, $x > 0$) nước tinh khiết vào bình thì khối lượng đường không đổi (vẫn bằng $%s\\text{ g}$), còn khối lượng dung dịch mới là $%s + x$ ($\\text{g}$).\\*
Theo đề bài, ta lập được tỉ lệ thức mới:\\*
$$\\frac{%s}{%s + x} = \\frac{1}{%s}$$\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta có:\\*
$%s + x = %s \\cdot %s = %s$\\*
$x = %s - %s = %s$ ($\\text{g}$, thỏa mãn $x > 0$).\\*
Vậy khối lượng nước tinh khiết đã đổ thêm là $%s\\text{ g}$.'''
                   % (mau1, dd_ban_dau, mau1, dd_ban_dau, mau1, duong,
                      duong, dd_ban_dau,
                      duong, dd_ban_dau, mau2,
                      dd_ban_dau, duong, mau2, dd_luc_sau,
                      dd_luc_sau, dd_ban_dau, nuoc_them,
                      nuoc_them))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
