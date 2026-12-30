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


def bt_dang14_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    n = random.choice([4, 5, 6])
    c_n = n * (n - 1) // 2
    tot_seg = (n + 1) * n // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.3,0);\n'
        '\\draw[line width=1pt, ->] (O)--(3.9,1.5);\n'
        '\\draw[line width=1pt, ->] (O)--(2.4,2.8);\n'
        '\\draw[line width=1pt, ->] (O)--(0.5,3.2);\n'
        '\\fill (O) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (3.2,0) circle (1.2pt) node[below] {$A_1$};\n'
        '\\fill (2.9,1.12) circle (1.2pt) node[below right] {$A_2$};\n'
        '\\fill (1.8,2.1) circle (1.2pt) node[above left] {$A_3$};\n'
        '\\fill (0.38,2.45) circle (1.2pt) node[left] {$A_4$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    pts_str = ', '.join(['$A_%d$' % i for i in range(1, n + 1)])
    noidungcauhoi = (
        'Cho $%d$ tia phân biệt chung gốc $%s$ không có hai tia nào đối nhau. Trên mỗi tia lấy một điểm khác $%s$, lần lượt là %s sao cho trong $%d$ điểm (gồm $%s$ và %s) không có ba điểm nào thẳng hàng (minh họa trường hợp $4$ tia như hình vẽ).\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số góc đỉnh $%s$ tạo bởi $%d$ tia đã cho và số đoạn thẳng nối hai trong $%d$ điểm %s. Giải thích vì sao hai kết quả đó bằng nhau.\n'
        '\\item Nếu tính thêm cả các đoạn thẳng có một đầu mút là $%s$ thì trong hình có tất cả bao nhiêu đoạn thẳng nối hai trong $%d$ điểm đã nêu?\n'
        '\\end{enumEX}'
    ) % (n, v, v, pts_str, n + 1, v, pts_str, tikz, v, n, n, pts_str, v, n + 1)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Số góc đỉnh $%s$ tạo bởi $%d$ tia chung gốc là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\n'
        '- Số đoạn thẳng nối hai trong $%d$ điểm %s là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).\\\\\n'
        'Hai kết quả bằng nhau vì mỗi điểm $A_i$ ứng với duy nhất một tia $%sA_i$, nên mỗi cặp hai điểm $(A_i, A_j)$ tạo thành một đoạn thẳng ứng tương ứng $1-1$ với một cặp hai tia $(%sA_i, %sA_j)$ tạo thành một góc.\n'
        '\\item Với $%d + 1 = %d$ điểm phân biệt (không có $3$ điểm thẳng hàng), tổng số đoạn thẳng là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng) (bằng $%d$ đoạn nối các $A_i$ cộng với $%d$ đoạn từ $%s$ đến các $A_i$).\n'
        '\\end{enumEX}'
    ) % (v, n, n, n - 1, c_n, n, pts_str, n, n - 1, c_n, v, v, v, n, n + 1, n + 1, n, tot_seg, c_n, n, v)
    return _p4_wrap(noidungcauhoi, loigiai)
