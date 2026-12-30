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


def bt_dang20_p4_b5_c8_hh6(self):
    # Real-world 5: Camera / den chieu sang goc san O voi m tia bo sung
    pts = random.sample(['A', 'B', 'C', 'D', 'E'], 5)
    pA, pB, pC, pD, pE = pts
    m = random.choice([2, 3])
    tot_rays = 2 + m
    tot_ang = tot_rays * (tot_rays - 1) // 2
    diff = tot_ang - 1
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.6,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.4,3.1) node[above right] {$y$};\n'
        '\\fill (O) circle (1.3pt) node[below left] {$O$};\n'
        '\\fill (2.5,1.1) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (3.5,2.0) circle (1.2pt) node[right] {$%s$};\n'
        '\\fill (2.2,0) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (1.4,1.81) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (0.6,2.2) circle (1.2pt) node[left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE)
    noidungcauhoi = (
        'Một đèn chiếu sáng đặt tại góc sân $O$ có vùng quét giới hạn bởi góc $\\widehat{xOy}$ (không phải góc bẹt). Trên sân có năm cột mốc tại các vị trí $%s, %s, %s, %s, %s$ như hình vẽ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết những cột mốc nào nằm trong vùng chiếu sáng $\\widehat{xOy}$, những cột mốc nào nằm trên biên (cạnh) hoặc ở vùng khuất bên ngoài góc $\\widehat{xOy}$.\n'
        '\\item Nếu lắp thêm tại $O$ đúng $%d$ chùm tia sáng phụ chia đều bên trong góc $\\widehat{xOy}$, hỏi lúc đó có tất cả bao nhiêu góc đỉnh $O$ tạo bởi hai tia bất kì (tăng thêm bao nhiêu góc so với góc $\\widehat{xOy}$ ban đầu)?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pE, tikz, m)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Hai cột mốc $%s$ và $%s$ nằm hẳn bên trong góc $\\widehat{xOy}$ nên nằm trong vùng chiếu sáng.\\\\\n'
        '- Hai cột mốc $%s \\in Ox$ và $%s \\in Oy$ nằm trên hai cạnh biên của góc (không phải điểm trong); cột mốc $%s$ nằm phía trên ngoài tia $Oy$ nên ở vùng khuất.\n'
        '\\item Tổng số tia chung gốc $O$ sau khi lắp thêm $%d$ tia phụ là: $2 + %d = %d$ (tia, không có hai tia nào đối nhau).\\\\\n'
        'Tổng số góc đỉnh $O$ tạo thành là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\n'
        'Vậy số góc đỉnh $O$ tăng thêm so với $1$ góc ban đầu là: $%d - 1 = %d$ (góc).\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pE, m, m, tot_rays, tot_rays, tot_rays - 1, tot_ang, tot_ang, diff)
    return _p4_wrap(noidungcauhoi, loigiai)
