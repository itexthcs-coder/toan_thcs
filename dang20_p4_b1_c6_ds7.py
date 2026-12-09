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

def bt_dang20_p4_b1_c6_ds7(self):
    # Dạng 20: Ứng dụng trong Kinh tế & Chia lợi nhuận kinh doanh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            p = random.choice([3, 4, 5, 7])
            q = random.choice([5, 7, 8, 9, 11])
            if p < q and math.gcd(p, q) == 1:
                break
        mau_trich = random.choice([6, 7, 8, 9, 10])
        k = mau_trich * random.choice([2, 3, 4]) # Đảm bảo phần của người 2 chia hết cho mau_trich
        lai1 = p * k
        lai2 = q * k
        tong_lai = lai1 + lai2
        tien_thuong = lai2 // mau_trich
        thuc_nhan2 = lai2 - tien_thuong

        noidungcauhoi = ('''Hai nhà đầu tư cùng góp vốn mở một cửa hàng kinh doanh thiết bị giáo dục theo tỉ lệ $%s : %s$. Sau một năm hoạt động, cửa hàng thu được khoản lợi nhuận ròng là $%s$ triệu đồng và được chia theo đúng tỉ lệ vốn góp ban đầu. Tuy nhiên, người góp vốn nhiều hơn quyết định trích lại $\\frac{1}{%s}$ số tiền lãi được chia của mình để thưởng cho nhân viên. Tính số tiền lãi thực nhận của mỗi nhà đầu tư.'''
                         % (p, q, tong_lai, mau_trich))

        loigiai = ('''Gọi số tiền lãi được chia ban đầu của nhà đầu tư thứ nhất và nhà đầu tư thứ hai lần lượt là $x$ (triệu đồng) và $y$ (triệu đồng), với $x, y > 0$.\\*
Vì lợi nhuận được chia theo đúng tỉ lệ vốn góp $%s : %s$ nên ta có tỉ lệ thức:\\*
$$\\frac{x}{y} = \\frac{%s}{%s}$$\\*
Đặt $\\frac{x}{%s} = \\frac{y}{%s} = k$ ($k > 0$), suy ra $x = %sk$ và $y = %sk$.\\*
Tổng lợi nhuận ròng của cửa hàng là $%s$ triệu đồng nên ta có:\\*
$x + y = %s \\Rightarrow %sk + %sk = %s \\Rightarrow %sk = %s \\Rightarrow k = %s$ (thỏa mãn $k > 0$).\\*
Số tiền lãi được chia ban đầu của mỗi nhà đầu tư là:\\*
- Nhà đầu tư thứ nhất: $x = %s \\cdot %s = %s$ (triệu đồng).\\*
- Nhà đầu tư thứ hai: $y = %s \\cdot %s = %s$ (triệu đồng).\\*
Số tiền nhà đầu tư thứ hai trích lại để thưởng cho nhân viên là: $%s \\cdot \\frac{1}{%s} = %s$ (triệu đồng).\\*
Số tiền lãi thực nhận của nhà đầu tư thứ hai là: $%s - %s = %s$ (triệu đồng).\\*
Vậy số tiền lãi thực nhận của nhà đầu tư thứ nhất là $%s$ triệu đồng và của nhà đầu tư thứ hai là $%s$ triệu đồng.'''
                   % (p, q, p, q,
                      p, q, p, q,
                      tong_lai,
                      tong_lai, p, q, tong_lai, p + q, tong_lai, k,
                      p, k, lai1,
                      q, k, lai2,
                      lai2, mau_trich, tien_thuong,
                      lai2, tien_thuong, thuc_nhan2,
                      lai1, thuc_nhan2))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
