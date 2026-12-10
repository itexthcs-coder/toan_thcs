# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
from functools import wraps

def bt_dang18_p4_b2_c7_ds7(self):
    # Dạng 18: Ứng dụng thực tế - Diện tích mảnh vườn chữ nhật (Hình học)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nua_cv = random.choice([18, 20, 22, 24])
        chu_vi = 2 * nua_cv
        x1 = nua_cv // 2 - 4
        x2 = nua_cv // 2
        x3 = nua_cv // 2 + 4

        s1 = -x1 * x1 + nua_cv * x1
        s2 = -x2 * x2 + nua_cv * x2
        s3 = -x3 * x3 + nua_cv * x3

        tikz_code = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4.5,0);
\\coordinate (C) at (4.5,2.2);
\\coordinate (D) at (0,2.2);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\fill (A) circle (1pt);
\\fill (B) circle (1pt);
\\fill (C) circle (1pt);
\\fill (D) circle (1pt);
\\node[below] at (2.25,0) {Chiều dài};
\\node[left] at (0,1.1) {$x$ (m)};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Bác An có một cuộn lưới thép dài $%s\\text{ m}$ dùng để rào kín xung quanh một mảnh vườn hình chữ nhật. Gọi $x$ ($\\text{m}$) là chiều rộng của mảnh vườn ($0 < x < %s$).\\*
%s
a) Viết đa thức $S(x)$ biểu thị diện tích của mảnh vườn (tính theo $\\text{m}^2$). Thu gọn, sắp xếp đa thức $S(x)$ theo lũy thừa giảm dần của biến và xác định bậc, hệ số cao nhất, hệ số tự do của nó.\\*
b) Tính giá trị của $S(x)$ tại $x = %s$; $x = %s$ và $x = %s$ để cho biết trong ba kích thước trên, chọn chiều rộng nào thì diện tích mảnh vườn lớn nhất.'''
                         % (chu_vi, nua_cv, tikz_code, x1, x2, x3))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Nửa chu vi của mảnh vườn hình chữ nhật là: $%s : 2 = %s$ ($\\text{m}$).\\*
Vì chiều rộng của mảnh vườn là $x$ ($\\text{m}$) nên chiều dài của mảnh vườn là $%s - x$ ($\\text{m}$).\\*
Đa thức biểu thị diện tích của mảnh vườn là:\\*
$S(x) = x \\cdot (%s - x) = %sx - x^2 = -x^2 + %sx$.\\*
Đa thức $S(x)$ có bậc là $2$, hệ số cao nhất là $-1$ và hệ số tự do là $0$.
\\item Ta tính giá trị của $S(x)$ tại các giá trị $x$ đã cho:\\*
- Tại $x = %s$: $S(%s) = -%s^2 + %s \\cdot %s = -%s + %s = %s$ ($\\text{m}^2$).\\*
- Tại $x = %s$: $S(%s) = -%s^2 + %s \\cdot %s = -%s + %s = %s$ ($\\text{m}^2$).\\*
- Tại $x = %s$: $S(%s) = -%s^2 + %s \\cdot %s = -%s + %s = %s$ ($\\text{m}^2$).\\*
So sánh ba kết quả trên ($%s > %s$), ta thấy khi chọn chiều rộng $x = %s\\text{ m}$ thì diện tích mảnh vườn lớn nhất (đạt $%s\\text{ m}^2$).
\\end{enumEX}'''
                   % (chu_vi, nua_cv, nua_cv,
                      nua_cv, nua_cv, nua_cv,
                      x1, x1, x1, nua_cv, x1, x1 * x1, nua_cv * x1, s1,
                      x2, x2, x2, nua_cv, x2, x2 * x2, nua_cv * x2, s2,
                      x3, x3, x3, nua_cv, x3, x3 * x3, nua_cv * x3, s3,
                      s2, s1, x2, s2))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
