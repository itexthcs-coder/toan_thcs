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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang6_p4_b5_c8_hh6(self):
    k = random.choice([3, 4])
    pM = random.choice(['M', 'P', 'K'])
    ang_M = k * (k - 1) // 2
    tot_all = ang_M + 3 * k
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (2.8,2.2);\n'
        '\\draw[line width=1pt] (0,0)--(5.6,0);\n'
        '\\foreach \\x/\\lbl in {1.2/A_1, 2.6/A_2, 4.4/A_3} {\n'
        '  \\draw[line width=1pt] (M)--(\\x,0);\n'
        '  \\fill (\\x,0) circle (1pt) node[below] {$\\lbl$};\n'
        '}\n'
        '\\fill (M) circle (1pt) node[above] {$%s$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (5.6,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % pM
    pts_str = ', '.join(['$A_%d$' % i for i in range(1, k + 1)])
    sb_list = ', '.join(['$\\widehat{xA_%dy}$' % i for i in range(1, k + 1)])
    noidungcauhoi = (
        'Cho đường thẳng $xy$, lấy $%d$ điểm phân biệt %s nằm trên đường thẳng $xy$ và điểm $%s$ không nằm trên đường thẳng $xy$. Nối $%s$ với tất cả $%d$ điểm đó (minh họa trường hợp $3$ điểm như hình vẽ).\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các góc bẹt được tạo thành trên hình vẽ.\n'
        '\\item Tính tổng số góc (kể cả góc bẹt) có đỉnh là một trong $%d$ điểm đã cho ($%s$ và %s), phân biệt rõ số góc tại $%s$, số góc không bẹt trên $xy$ và số góc bẹt.\n'
        '\\end{enumEX}'
    ) % (k, pts_str, pM, pM, k, tikz, k + 1, pM, pts_str, pM)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tại mỗi điểm trong $%d$ điểm trên đường thẳng $xy$ đều có hai tia đối nhau nằm trên $xy$ tạo thành $1$ góc bẹt. Vậy có $%d$ góc bẹt là: %s.\n'
        '\\item - Tại đỉnh $%s$ có $%d$ tia (không có hai tia đối nhau) nên có $\\dfrac{%d \\cdot %d}{2} = %d$ (góc không bẹt).\\\\\n'
        '- Tại mỗi điểm $A_i$ ($i = 1, \\ldots, %d$) trên $xy$ có $3$ tia $A_ix, A_iy, A_i%s$ tạo thành $3$ góc (gồm $2$ góc không bẹt $\\widehat{xA_i%s}, \\widehat{%sA_iy}$ và $1$ góc bẹt $\\widehat{xA_iy}$). Vậy $%d$ điểm trên $xy$ có $2 \\cdot %d = %d$ góc không bẹt và $%d$ góc bẹt.\\\\\n'
        'Tổng số góc trên hình vẽ là: $%d + %d + %d = %d$ (góc).\n'
        '\\end{enumEX}'
    ) % (k, k, sb_list, pM, k, k, k - 1, ang_M, k, pM, pM, pM, k, k, 2 * k, k, ang_M, 2 * k, k, tot_all)
    return _p4_wrap(noidungcauhoi, loigiai)
