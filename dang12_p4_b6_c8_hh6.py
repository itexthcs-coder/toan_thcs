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


def bt_dang12_p4_b6_c8_hh6(self):
    v = random.choice(['O', 'I', 'M'])
    k = random.choice([2, 3, 4, 5])
    # x'Oy (nhon) = a, xOy (tu) = k*a voi a + k*a = 180
    a = 180 // (k + 1)
    obt = k * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(-2.5,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.5,0) node[right] {$x\'$};\n'
        '\\draw[line width=1pt, ->] (O)--(-1.4,-1.8) node[below left] {$y\'$};\n'
        '\\draw[line width=1pt, ->] (O)--(1.4,1.8) node[above right] {$y$};\n'
        '\\fill (O) circle (1pt) node[above left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    noidungcauhoi = (
        'Cho hai đường thẳng $xx\'$ và $yy\'$ cắt nhau tại $%s$ như hình vẽ dưới đây, tạo thành hai cặp góc đối nhau có tổng $\\widehat{x\'%sy} + \\widehat{x%sy} = 180^\\circ$ và $\\widehat{x%sy\'} = \\widehat{x\'%sy}$, $\\widehat{x\'%sy\'} = \\widehat{x%sy}$. Biết góc tù $\\widehat{x%sy}$ có số đo gấp $%d$ lần góc nhọn $\\widehat{x\'%sy}$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo của tất cả các góc không phải góc bẹt có đỉnh $%s$ trên hình vẽ.\n'
        '\\item Kể tên đầy đủ các góc nhọn, góc tù và góc bẹt có đỉnh $%s$ trên hình.\n'
        '\\end{enumEX}'
    ) % (v, v, v, v, v, v, v, v, k, v, tikz, v, v)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $\\widehat{x%sy} = %d \\cdot \\widehat{x\'%sy}$ và $\\widehat{x\'%sy} + \\widehat{x%sy} = 180^\\circ$ nên tổng hai góc bằng $%d + 1 = %d$ lần góc $\\widehat{x\'%sy}$.\\\\\n'
        'Do đó: $\\widehat{x\'%sy} = \\widehat{x%sy\'} = 180^\\circ : %d = %d^\\circ$;\\\\\n'
        '$\\widehat{x%sy} = \\widehat{x\'%sy\'} = %d \\cdot %d^\\circ = %d^\\circ$.\n'
        '\\item Trên hình có $6$ góc đỉnh $%s$, phân loại như sau:\\\\\n'
        '- $2$ góc nhọn: $\\widehat{x\'%sy}$ và $\\widehat{x%sy\'}$ (cùng bằng $%d^\\circ$);\\\\\n'
        '- $2$ góc tù: $\\widehat{x%sy}$ và $\\widehat{x\'%sy\'}$ (cùng bằng $%d^\\circ$);\\\\\n'
        '- $2$ góc bẹt: $\\widehat{x%sx\'}$ và $\\widehat{y%sy\'}$ (cùng bằng $180^\\circ$).\n'
        '\\end{enumEX}'
    ) % (v, k, v, v, v, k, k + 1, v, v, v, k + 1, a, v, v, k, a, obt, v, v, v, a, v, v, obt, v, v)
    return _p4_wrap(noidungcauhoi, loigiai)
