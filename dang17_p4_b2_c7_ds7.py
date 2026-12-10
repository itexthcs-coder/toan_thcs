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

def bt_dang17_p4_b2_c7_ds7(self):
    # Dạng 17: Ứng dụng thực tế - Chi phí sản xuất và điểm hòa vốn (Kinh tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        lai_1sp = random.choice([40, 50, 60, 80])
        von_sp = random.choice([100, 120, 150])
        gia_ban = von_sp + lai_1sp
        so_sp_hv = random.choice([150, 200, 250, 300])
        von_co_dinh = lai_1sp * so_sp_hv

        noidungcauhoi = ('''Một xưởng thủ công đầu tư chi phí mua máy móc ban đầu và sản xuất một loại sản phẩm với các số liệu được thống kê trong bảng sau:\\*
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Khoản mục} & \\textbf{Giá trị (nghìn đồng)} \\\\
\\hline
Chi phí máy móc cố định ban đầu & $%s$ \\\\
\\hline
Chi phí nguyên vật liệu cho $1$ sản phẩm & $%s$ \\\\
\\hline
Giá bán ra thị trường của $1$ sản phẩm & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Gọi $x$ là số sản phẩm xưởng sản xuất và bán hết ($x \\in \\mathbb{N}^*$).\\*
a) Lập đa thức $L(x)$ (đơn vị: nghìn đồng) biểu thị lợi nhuận thu được sau khi bán $x$ sản phẩm (biết lợi nhuận bằng doanh thu trừ đi tổng chi phí). Xác định hệ số cao nhất và hệ số tự do của $L(x)$.\\*
b) Tìm nghiệm của đa thức $L(x)$ và cho biết ý nghĩa thực tế của nghiệm này.'''
                         % (von_co_dinh, von_sp, gia_ban))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Doanh thu khi bán $x$ sản phẩm là $%sx$ (nghìn đồng).\\*
Tổng chi phí để sản xuất $x$ sản phẩm (gồm chi phí máy móc ban đầu và chi phí nguyên vật liệu) là: $%s + %sx$ (nghìn đồng).\\*
Đa thức biểu thị lợi nhuận thu được sau khi bán $x$ sản phẩm là:\\*
$L(x) = %sx - (%s + %sx) = %sx - %sx - %s = %sx - %s$.\\*
Đa thức $L(x)$ có bậc là $1$, hệ số cao nhất là $%s$ và hệ số tự do là $-%s$.
\\item Cho $L(x) = 0$, ta được: $%sx - %s = 0 \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\*
Vậy nghiệm của đa thức $L(x)$ là $x = %s$.\\*
Ý nghĩa thực tế: Khi sản xuất và bán được $%s$ sản phẩm thì lợi nhuận bằng $0$, tức là xưởng vừa thu hồi đủ vốn đầu tư ban đầu (điểm hòa vốn).
\\end{enumEX}'''
                   % (gia_ban, von_co_dinh, von_sp,
                      gia_ban, von_co_dinh, von_sp, gia_ban, von_sp, von_co_dinh, lai_1sp, von_co_dinh,
                      lai_1sp, von_co_dinh,
                      lai_1sp, von_co_dinh, lai_1sp, von_co_dinh, so_sp_hv,
                      so_sp_hv, so_sp_hv))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
