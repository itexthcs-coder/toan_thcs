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

def bt_dang16_p4_b2_c7_ds7(self):
    # Dạng 16: Ứng dụng thực tế - Nhiệt độ thay đổi theo độ cao (Vật lí)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        giam = 6
        h_max = random.choice([3, 4, 5, 6])
        t0 = giam * h_max

        tikz_code = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (5,0);
\\coordinate (C) at (2.5,2.8);
\\coordinate (H) at (2.5,0);
\\draw[line width=1pt] (A)--(C)--(B)--cycle;
\\draw[line width=1pt, dashed] (C)--(H);
\\draw[line width=1pt] (2.5,0.25)--(2.75,0.25)--(2.75,0);
\\fill (A) circle (1pt) node[below] {Mặt đất ($x = 0$)};
\\fill (C) circle (1pt) node[above] {Độ cao $x$ (km)};
\\fill (H) circle (1pt);
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Khi lên cao, nhiệt độ không khí giảm dần theo quy luật: cứ lên cao thêm $1\\text{ km}$ thì nhiệt độ giảm đi $%s^\\circ\\text{C}$. Biết nhiệt độ tại mặt đất (độ cao $0\\text{ km}$) ở một vùng núi là $%s^\\circ\\text{C}$.\\*
%s
a) Viết đa thức $T(x)$ biểu thị nhiệt độ không khí (tính theo $^\\circ\\text{C}$) ở độ cao $x$ ($\\text{km}$) so với mặt đất. Xác định bậc, hệ số cao nhất và hệ số tự do của $T(x)$.\\*
b) Tìm nghiệm của đa thức $T(x)$ và giải thích ý nghĩa thực tế của nghiệm đó.'''
                         % (giam, t0, tikz_code))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Khi lên đến độ cao $x$ ($\\text{km}$), nhiệt độ không khí giảm đi $%sx$ ($^\\circ\\text{C}$) so với mặt đất.\\*
Vì nhiệt độ tại mặt đất là $%s^\\circ\\text{C}$ nên đa thức biểu thị nhiệt độ không khí ở độ cao $x$ ($\\text{km}$) là:\\*
$T(x) = %s - %sx = -%sx + %s$.\\*
Đa thức $T(x)$ có bậc là $1$, hệ số cao nhất là $-%s$ và hệ số tự do là $%s$.
\\item Cho $T(x) = 0$, ta được: $-%sx + %s = 0 \\Rightarrow %sx = %s \\Rightarrow x = %s$.\\*
Vậy nghiệm của đa thức $T(x)$ là $x = %s$.\\*
Ý nghĩa thực tế: Ở độ cao $%s\\text{ km}$ so với mặt đất thì nhiệt độ không khí bằng $0^\\circ\\text{C}$ (ngưỡng nước đóng băng).
\\end{enumEX}'''
                   % (giam, t0, t0, giam, giam, t0, giam, t0,
                      giam, t0, giam, t0, h_max,
                      h_max, h_max))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
