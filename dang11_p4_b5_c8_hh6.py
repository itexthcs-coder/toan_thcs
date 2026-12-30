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


def bt_dang11_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'I', 'M'])
    n = random.choice([2, 3, 4])
    rays = 2 * n
    tot = rays * (rays - 1) // 2
    non_str = tot - n
    if n == 2:
        line_cmd = '\\draw[line width=1pt] (-2.0,-0.8)--(2.0,0.8);\\draw[line width=1pt] (-1.2,1.6)--(1.2,-1.6);'
    elif n == 3:
        line_cmd = '\\draw[line width=1pt] (-2.1,0)--(2.1,0);\\draw[line width=1pt] (-1.5,-1.5)--(1.5,1.5);\\draw[line width=1pt] (-1.1,1.7)--(1.1,-1.7);'
    else:
        line_cmd = '\\draw[line width=1pt] (-2.1,0)--(2.1,0);\\draw[line width=1pt] (0,-1.8)--(0,1.8);\\draw[line width=1pt] (-1.6,-1.4)--(1.6,1.4);\\draw[line width=1pt] (-1.6,1.4)--(1.6,-1.4);'
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '%s\n'
        '\\fill (0,0) circle (1.5pt);\n'
        '\\node at (-22:0.46) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (line_cmd, v)
    noidungcauhoi = (
        'Cho $%d$ đường thẳng phân biệt cùng cắt nhau tại một điểm $%s$ (như hình vẽ).\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số tia phân biệt chung gốc $%s$ và tổng số góc (kể cả góc bẹt) có đỉnh $%s$ được tạo thành.\n'
        '\\item Tính số góc bẹt và số góc \\textbf{không phải} là góc bẹt có đỉnh $%s$.\n'
        '\\end{enumEX}'
    ) % (n, v, tikz, v, v, v)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi đường thẳng đi qua $%s$ bị $%s$ chia thành $2$ tia đối nhau, nên $%d$ đường thẳng phân biệt tạo thành $2 \\cdot %d = %d$ (tia phân biệt chung gốc $%s$).\\\\\n'
        'Tổng số góc (kể cả góc bẹt) đỉnh $%s$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\n'
        '\\item Vì có $%d$ đường thẳng đi qua $%s$ nên có đúng $%d$ cặp tia đối nhau, tạo thành $%d$ góc bẹt.\\\\\n'
        'Vậy số góc không phải góc bẹt có đỉnh $%s$ bằng: $%d - %d = %d$ (góc).\n'
        '\\end{enumEX}'
    ) % (v, v, n, n, rays, v, v, rays, rays - 1, tot, n, v, n, n, v, tot, n, non_str)
    return _p4_wrap(noidungcauhoi, loigiai)
