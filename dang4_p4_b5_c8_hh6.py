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


def bt_dang4_p4_b5_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'O'], 5)
    pA, pB, pC, pD, pO = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (4.2,2.4);\n'
        '\\coordinate (O) at (2.1,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(D);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (O) circle (1.2pt) node[above=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pO)
    noidungcauhoi = (
        'Quan sát hình chữ nhật $%s%s%s%s$ có hai đường chéo cắt nhau tại $%s$ như hình vẽ dưới đây:\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Gọi tên tất cả các góc có đỉnh là $%s$ và tất cả các góc có đỉnh là $%s$ (hai cạnh nằm trên các đoạn thẳng có trong hình vẽ).\n'
        '\\item Kể tên tất cả các góc có đỉnh $%s$ (phân biệt rõ các góc không phải góc bẹt và các góc bẹt), đồng thời giải thích vì sao $%s$ là điểm trong của góc $\\widehat{%s%s%s}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pO, tikz, pA, pB, pO, pO, pB, pA, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Các góc có đỉnh $%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ ($3$ góc).\\\\\n'
        '- Các góc có đỉnh $%s$ là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$ ($3$ góc).\n'
        '\\item Tại đỉnh $%s$ có $4$ tia $%s%s, %s%s, %s%s, %s%s$ tạo thành tất cả $6$ góc, gồm:\\\\\n'
        '- $4$ góc không phải góc bẹt là: $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$, $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$;\\\\\n'
        '- $2$ góc bẹt là: $\\widehat{%s%s%s}$ và $\\widehat{%s%s%s}$.\\\\\n'
        'Điểm $%s$ nằm giữa $%s$ và $%s$ thuộc hai cạnh $%s%s$ và $%s%s$ của góc $\\widehat{%s%s%s}$ nên $%s$ là điểm trong của góc $\\widehat{%s%s%s}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pC, pC, pA, pD, pB, pA, pD, pB, pA, pB, pD, pD, pB, pC, pA, pB, pC, pO, pO, pA, pO, pB, pO, pC, pO, pD, pA, pO, pB, pB, pO, pC, pC, pO, pD, pD, pO, pA, pA, pO, pC, pB, pO, pD, pO, pB, pD, pA, pB, pA, pD, pB, pA, pD, pO, pB, pA, pD)
    return _p4_wrap(noidungcauhoi, loigiai)
