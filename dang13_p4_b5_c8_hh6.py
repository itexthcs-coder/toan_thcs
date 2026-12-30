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


def bt_dang13_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    a = random.choice([1, 2])
    b = random.choice([1, 2])
    tot_rays = 3 + a + b
    tot_ang = tot_rays * (tot_rays - 1) // 2
    contain_y = (a + 1) * (b + 1)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.3,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.9,1.3) node[right] {$t_1$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.2,3.0) node[above right] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(0.8,3.3) node[above] {$s_1$};\n'
        '\\draw[line width=1pt, ->] (O)--(-0.4,3.1) node[above left] {$z$};\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    noidungcauhoi = (
        'Cho góc $\\widehat{x%sz}$ không phải góc bẹt. Tia $%sy$ nằm trong góc $\\widehat{x%sz}$; lấy thêm $%d$ tia phân biệt nằm trong góc $\\widehat{x%sy}$ và $%d$ tia phân biệt nằm trong góc $\\widehat{y%sz}$ (minh họa một trường hợp ở hình vẽ dưới đây).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng số tia chung gốc $%s$ và tổng số góc có đỉnh $%s$ trên hình vẽ.\n'
        '\\item Trong tất cả các góc đó, có bao nhiêu góc chứa tia $%sy$ nằm hoàn toàn bên trong góc? Giải thích cách đếm.\n'
        '\\end{enumEX}'
    ) % (v, v, v, a, v, b, v, tikz, v, v, v)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số tia phân biệt chung gốc $%s$ gồm $3$ tia $%sx, %sy, %sz$ cộng với $%d + %d = %d$ tia vẽ thêm, là: $3 + %d = %d$ (tia).\\\\\n'
        'Vì không có hai tia nào đối nhau nên tổng số góc đỉnh $%s$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\n'
        '\\item Để một góc chứa tia $%sy$ nằm hoàn toàn bên trong, một cạnh của góc phải nằm về phía $%sx$ (gồm tia $%sx$ và $%d$ tia trong $\\widehat{x%sy}$, có $%d + 1 = %d$ lựa chọn), cạnh còn lại phải nằm về phía $%sz$ (gồm tia $%sz$ và $%d$ tia trong $\\widehat{y%sz}$, có $%d + 1 = %d$ lựa chọn).\\\\\n'
        'Theo quy tắc nhân, số góc thỏa mãn là: $%d \\cdot %d = %d$ (góc).\n'
        '\\end{enumEX}'
    ) % (v, v, v, v, a, b, a + b, a + b, tot_rays, v, tot_rays, tot_rays - 1, tot_ang, v, v, v, a, v, a, a + 1, v, v, b, v, b, b + 1, a + 1, b + 1, contain_y)
    return _p4_wrap(noidungcauhoi, loigiai)
