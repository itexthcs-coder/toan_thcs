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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang19_p3_b5_c8_hh6(self):
    # Real-world 4: Nut giao thong co n con duong thang cat nhau tai tam O -> so goc khong bet
    n = random.choice([2, 3, 4])
    rays = 2 * n
    tot = rays * (rays - 1) // 2
    non_str = tot - n
    kq_str = str(non_str)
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
        '\\node at (-22:0.46) {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % line_cmd
    noidungcauhoi = ('Tại một ngã giao thông trung tâm $O$ có $%d$ con đường thẳng phân biệt cùng cắt nhau tại điểm $O$ (như sơ đồ dưới đây), chia thành $%d$ nhánh đường xuất phát từ $O$.\\\\\n%sHỏi hai nhánh đường bất kì tại $O$ (không thẳng hàng) tạo thành tất cả bao nhiêu góc \\textbf{không phải} là góc bẹt có đỉnh $O$?' % (n, rays, tikz))
    loigiai = ('Từ tâm $O$ có $2 \\cdot %d = %d$ tia (nhánh đường) phân biệt chung gốc $O$.\\\\\nTổng số góc (kể cả góc bẹt) tạo bởi $%d$ tia chung gốc $O$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nVì có $%d$ con đường thẳng qua $O$ nên có đúng $%d$ cặp tia đối nhau, tạo thành $%d$ góc bẹt.\\\\\nVậy số góc không phải là góc bẹt đỉnh $O$ bằng: $%d - %d = %d$ (góc).' % (n, rays, rays, rays, rays - 1, tot, n, n, n, tot, n, non_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
