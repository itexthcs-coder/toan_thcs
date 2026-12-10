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

def bt_dang19_p4_b2_c7_ds7(self):
    # Dạng 19: Ứng dụng thực tế - Quãng đường còn lại của xe tải (Giao thông)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v1 = random.choice([45, 50, 55])
        s1 = v1 * 2
        v2 = random.choice([60, 70, 75, 80])
        t2_ans = random.choice([2, 3, 4])
        tong_s = s1 + v2 * t2_ans
        s_con = tong_s - s1

        tikz_code = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (M) at (2.2,0);
\\coordinate (B) at (6,0);
\\draw[line width=1pt] (A)--(B);
\\fill (A) circle (1pt) node[below] {Kho A};
\\fill (M) circle (1pt) node[below] {Sau $2$ giờ};
\\fill (B) circle (1pt) node[below] {Cảng B};
\\node[above] at (1.1,0) {$%s\\text{ km/h}$};
\\node[above] at (4.1,0) {$%s\\text{ km/h}$ ($x$ giờ)};
\\end{tikzpicture}
\\end{center}''' % (v1, v2)

        noidungcauhoi = ('''Một xe tải khởi hành từ kho hàng A đi đến cảng B cách nhau $%s\\text{ km}$. Trong $2$ giờ đầu, xe chạy với vận tốc không đổi là $%s\\text{ km/h}$. Sau đó, xe tăng tốc và chạy đều với vận tốc $%s\\text{ km/h}$ trong $x$ giờ tiếp theo cho đến khi tới cảng B.\\*
%s
a) Hãy viết đa thức $D(x)$ biểu thị quãng đường còn lại (tính theo $\\text{km}$) mà xe tải phải đi để đến cảng B sau khi chạy thêm $x$ giờ ở chặng sau. Tìm hệ số cao nhất và hệ số tự do của $D(x)$.\\*
b) Tìm nghiệm của đa thức $D(x)$ để xác định thời gian xe chạy ở chặng sau và tổng thời gian xe đi từ A đến B.'''
                         % (tong_s, v1, v2, tikz_code))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Quãng đường xe tải đi được trong $2$ giờ đầu là: $%s \\cdot 2 = %s$ ($\\text{km}$).\\*
Quãng đường xe tải đi được trong $x$ giờ tiếp theo là: $%sx$ ($\\text{km}$).\\*
Đa thức biểu thị quãng đường còn lại mà xe tải phải đi để đến cảng B là:\\*
$D(x) = %s - %s - %sx = -%sx + %s$.\\*
Đa thức $D(x)$ có bậc là $1$, hệ số cao nhất là $-%s$ và hệ số tự do là $%s$.
\\item Khi xe tải tới cảng B thì quãng đường còn lại bằng $0$, tức là $D(x) = 0$.\\*
Ta có: $-%sx + %s = 0 \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\*
Vậy nghiệm của đa thức $D(x)$ là $x = %s$.\\*
Do đó, thời gian xe chạy ở chặng sau là $%s$ giờ và tổng thời gian xe đi từ A đến B là: $2 + %s = %s$ (giờ).
\\end{enumEX}'''
                   % (v1, s1, v2,
                      tong_s, s1, v2, v2, s_con,
                      v2, s_con,
                      v2, s_con, v2, s_con, t2_ans,
                      t2_ans, t2_ans, t2_ans, 2 + t2_ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
