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


def bt_dang11_p3_b3_c9_ds6(self):
    x_val = random.randint(6, 14)
    d = random.choice([4, 6, 8])
    a = x_val + random.randint(2, 5)
    b = x_val
    c = 2 * x_val + d
    d_col = 3 * x_val
    while d_col <= c:
        x_val += 2
        a = x_val + 3
        b = x_val
        c = 2 * x_val + d
        d_col = 3 * x_val
    diff = d_col - b
    tot = a + b + c + d_col
    kq_str = str(tot)
    noidungcauhoi = (
        'Bảng thống kê chiều cao bốn cột trong một biểu đồ cột được cho như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Cột & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Giá trị & $%d$ & $x$ & $2x + %d$ & $3x$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biết cột $D$ cao nhất, cột $B$ thấp nhất và hiệu chiều cao giữa hai cột $D$ và $B$ bằng $%d$. Tính tổng giá trị của cả bốn cột.'
    ) % (a, d, diff)
    loigiai = 'Vì $D - B = 3x - x = 2x = %d$ nên $x = %d$.\\\\\nGiá trị của các cột là: $A = %d, B = %d, C = 2 \\cdot %d + %d = %d, D = 3 \\cdot %d = %d$.\\\\\nTổng bốn cột là: $%d + %d + %d + %d = %d$. Vậy đáp án là $%d$.' % (diff, x_val, a, b, x_val, d, c, x_val, d_col, a, b, c, d_col, tot, tot)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
