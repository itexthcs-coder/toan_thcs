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

def bt_dang14_p4_b1_c6_ds7(self):
    # Dạng 14: Bài toán hình học thuần túy (tỉ số kích thước và diện tích hình chữ nhật)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            p = random.choice([2, 3, 4])
            q = random.choice([5, 7, 8])
            if p < q and math.gcd(p, q) == 1:
                p_moi = p + 1
                if p_moi < q:
                    break
        k = random.choice([3, 4, 5, 6])
        tang = k # Vì (p*k + tang)/(q*k) = (p+1)/q => tang = k
        rong = p * k
        dai = q * k
        dien_tich = rong * dai

        noidungcauhoi = ('''Một hình chữ nhật $ABCD$ có chiều rộng $AB$ và chiều dài $BC$ lập thành tỉ lệ thức $\\frac{AB}{BC} = \\frac{%s}{%s}$. Nếu tăng chiều rộng thêm $%s\\text{ cm}$ và giữ nguyên chiều dài thì tỉ số giữa chiều rộng mới và chiều dài bằng $\\frac{%s}{%s}$. Tính diện tích hình chữ nhật $ABCD$ ban đầu.\\*
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (D) at (6,0);
    \\coordinate (C) at (6,3.2);
    \\coordinate (B) at (0,3.2);
    \\coordinate (M) at (0,4.2);
    \\coordinate (N) at (6,4.2);
    \\draw[line width=1pt] (A)--(D)--(C)--(B)--cycle;
    \\draw[line width=1pt, dashed] (B)--(M)--(N)--(C);
    \\fill (A) circle (1pt) node[below left] {$A$};
    \\fill (D) circle (1pt) node[below right] {$D$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (B) circle (1pt) node[left] {$B$};
    \\fill (M) circle (1pt) node[left] {$M$};
    \\fill (N) circle (1pt) node[right] {$N$};
\\end{tikzpicture}
\\end{center}'''
                         % (p, q, tang, p_moi, q))

        loigiai = ('''Gọi chiều rộng $AB$ và chiều dài $BC$ của hình chữ nhật ban đầu lần lượt là $x$ ($\\text{cm}$) và $y$ ($\\text{cm}$), với $x, y > 0$.\\*
Theo đề bài, ban đầu ta có tỉ lệ thức: $\\frac{x}{y} = \\frac{%s}{%s}$ \\quad (1).\\*
Khi tăng chiều rộng thêm $%s\\text{ cm}$, chiều rộng mới là $x + %s$ ($\\text{cm}$) và ta có tỉ lệ thức:\\*
$\\frac{x + %s}{y} = \\frac{%s}{%s}$ \\quad (2).\\*
Từ (1) suy ra $y = \\frac{%s}{%s}x$. Thay vào (2), ta có:\\*
$(x + %s) \\cdot %s = %s \\cdot \\frac{%s}{%s}x$\\*
$%sx + %s = %sx$\\*
$%sx = %s \\Rightarrow x = %s$ ($\\text{cm}$).\\*
Suy ra chiều dài $y = \\frac{%s \\cdot %s}{%s} = %s$ ($\\text{cm}$).\\*
Diện tích hình chữ nhật $ABCD$ ban đầu là: $S = %s \\cdot %s = %s$ ($\\text{cm}^2$).\\*
Vậy diện tích hình chữ nhật ban đầu là $%s\\text{ cm}^2$.'''
                   % (p, q,
                      tang, tang,
                      tang, p_moi, q,
                      q, p,
                      tang, q, p_moi, q, p,
                      q, tang * q, p_moi * q // p if (p_moi * q) % p == 0 else '%s' % p_moi,
                      1, tang, rong,
                      q, rong, p, dai,
                      rong, dai, dien_tich,
                      dien_tich))
        # Sửa lại bước biến đổi đại số cho chuẩn xác 100% mọi trường hợp p, q
        loigiai = ('''Gọi chiều rộng $AB$ và chiều dài $BC$ của hình chữ nhật ban đầu lần lượt là $x$ ($\\text{cm}$) và $y$ ($\\text{cm}$), với $x, y > 0$.\\*
Đặt $\\frac{x}{y} = \\frac{%s}{%s} = k$ ($k > 0$), suy ra $x = %sk$ và $y = %sk$.\\*
Khi tăng chiều rộng thêm $%s\\text{ cm}$, chiều rộng mới là $%sk + %s$ ($\\text{cm}$). Theo đề bài ta lập được tỉ lệ thức:\\*
$$\\frac{%sk + %s}{%sk} = \\frac{%s}{%s}$$\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta có:\\*
$(%sk + %s) \\cdot %s = %sk \\cdot %s$\\*
$%sk + %s = %sk$\\*
$%sk = %s \\Rightarrow k = %s$ (thỏa mãn $k > 0$).\\*
Do đó chiều rộng ban đầu là $x = %s \\cdot %s = %s$ ($\\text{cm}$), chiều dài là $y = %s \\cdot %s = %s$ ($\\text{cm}$).\\*
Diện tích hình chữ nhật $ABCD$ ban đầu là: $S = %s \\cdot %s = %s$ ($\\text{cm}^2$).\\*
Vậy diện tích hình chữ nhật ban đầu là $%s\\text{ cm}^2$.'''
                   % (p, q, p, q,
                      tang, p, tang,
                      p, tang, q, p_moi, q,
                      p, tang, q, q, p_moi,
                      p * q, tang * q, q * p_moi,
                      q * p_moi - p * q, tang * q, k,
                      p, k, rong, q, k, dai,
                      rong, dai, dien_tich,
                      dien_tich))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
