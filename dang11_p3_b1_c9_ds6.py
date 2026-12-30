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


def bt_dang11_p3_b1_c9_ds6(self):
    # Tong 5 cot = 100%, cho 3 cot va o 4 gap k lan o 5
    p1_v, p2_v, p3_v, k = random.choice([
        (20, 25, 25, 2), # rem=30 -> 20, 10
        (15, 25, 20, 3), # rem=40 -> 30, 10
        (10, 20, 25, 2), # rem=45 -> 30, 15
        (15, 20, 35, 2), # rem=30 -> 20, 10
        (12, 23, 20, 2), # rem=45 -> 30, 15
    ])
    rem = 100 - (p1_v + p2_v + p3_v)
    p5_v = rem // (k + 1)
    p4_v = k * p5_v
    noidungcauhoi = (
        'Bảng sau thống kê tỉ lệ phần trăm phân bố $5$ nhóm phần tử rời nhau $N_1, N_2, N_3, N_4, N_5$ (tổng cộng $100\\%%$), biết tỉ lệ của nhóm $N_4$ gấp $%d$ lần tỉ lệ của nhóm $N_5$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $N_1$ & $N_2$ & $N_3$ & $N_4$ & $N_5$ \\\\\n'
        '\\hline\n'
        'Tỉ lệ & $%d\\%%$ & $%d\\%%$ & $%d\\%%$ & $?$ & $?$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Hỏi tỉ lệ phần trăm của nhóm $N_4$ là bao nhiêu (chỉ điền phần số, không ghi kí hiệu $\\%%$)?'
    ) % (k, p1_v, p2_v, p3_v)
    kq_str = str(p4_v)
    loigiai = ('Tổng tỉ lệ của nhóm $N_4$ và nhóm $N_5$ là: $100\\%% - (%d\\%% + %d\\%% + %d\\%%) = %d\\%%$.\\\\\nVì tỉ lệ của $N_4$ gấp $%d$ lần $N_5$ nên $%d\\%%$ ứng với $%d + 1 = %d$ phần bằng nhau.\\\\\nTỉ lệ của $N_5$ là $%d\\%% : %d = %d\\%%$, suy ra tỉ lệ của $N_4$ là $%d \\cdot %d\\%% = %d\\%%$. Vậy đáp án là $%d$.' % (p1_v, p2_v, p3_v, rem, k, rem, k, k + 1, rem, k + 1, p5_v, k, p5_v, p4_v, p4_v))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
