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


def bt_dang12_p4_b1_c9_ds6(self):
    pts = random.choice([('A', 'B', 'C', 'D', 'E'), ('M', 'N', 'P', 'Q', 'K')])
    pA, pB, pC, pD, pE = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (0,2.2);\n'
        '\\coordinate (C) at (2.4,2.2);\n'
        '\\coordinate (D) at (4.2,0);\n'
        '\\coordinate (E) at (2.4,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (C)--(E);\n'
        '\\draw[line width=1pt] (0.28,0)--(0.28,0.28)--(0,0.28);\n'
        '\\draw[line width=1pt] (0.28,2.2)--(0.28,1.92)--(0,1.92);\n'
        '\\draw[line width=1pt] (2.4,0.28)--(2.68,0.28)--(2.68,0);\n'
        '\\fill (A) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pE)
    noidungcauhoi = (
        'Quan sát hình vẽ gồm hình chữ nhật $%s%s%s%s$ và tam giác vuông $%s%s%s$ (với ba điểm $%s, %s, %s$ thẳng hàng):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bằng phương pháp quan sát hình vẽ, hãy lập bảng thống kê phân loại số lượng $9$ góc theo $4$ nhóm: góc nhọn ($\\widehat{%s%s%s}, \\widehat{%s%s%s}$), góc vuông (gồm bốn góc của hình chữ nhật $%s%s%s%s$ và góc $\\widehat{%s%s%s}$), góc tù ($\\widehat{%s%s%s}$) và góc bẹt ($\\widehat{%s%s%s}$).\n'
        '\\item Trong bảng thống kê vừa lập ở câu a), cột nào chứa số liệu, cột nào chứa dữ liệu không phải là số?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pE, pC, pE, pD, pA, pE, pD, tikz, pE, pC, pD, pC, pD, pE, pA, pB, pC, pE, pC, pE, pD, pB, pC, pD, pA, pE, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Quan sát và kiểm đếm các góc liệt kê trên hình:\\\\\n'
        '- Góc nhọn ($2$ góc): $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$;\\\\\n'
        '- Góc vuông ($5$ góc): $\\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}, \\widehat{%s%s%s}$ (tại $4$ đỉnh hình chữ nhật) và $\\widehat{%s%s%s}$ (tại đỉnh $%s$ của tam giác vuông);\\\\\n'
        '- Góc tù ($1$ góc): $\\widehat{%s%s%s}$;\\\\\n'
        '- Góc bẹt ($1$ góc): $\\widehat{%s%s%s}$.\\\\\n'
        'Bảng thống kê:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Loại góc & Góc nhọn & Góc vuông & Góc tù & Góc bẹt \\\\\n'
        '\\hline\n'
        'Số lượng & $2$ & $5$ & $1$ & $1$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\item Cột/hàng ``Loại góc\'\' chứa dữ liệu không phải là số; cột/hàng ``Số lượng\'\' ($2, 5, 1, 1$) là số liệu.\n'
        '\\end{enumEX}'
    ) % (pE, pC, pD, pC, pD, pE, pE, pA, pB, pA, pB, pC, pB, pC, pE, pC, pE, pA, pC, pE, pD, pE, pB, pC, pD, pA, pE, pD)
    return _p4_wrap(noidungcauhoi, loigiai)
