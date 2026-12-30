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


def bt_dang8_p4_b1_c9_ds6(self):
    n_tot = random.choice([200, 300, 400])
    p1, p2, p3 = random.choice([(25, 35, 22), (20, 40, 25), (30, 30, 25)])
    p4_true = 100 - (p1 + p2 + p3)
    p4_bad = p4_true + random.choice([6, 8])
    noidungcauhoi = (
        'Bảng sau thống kê tỉ lệ phần trăm $%d$ phần tử chia thành bốn nhóm rời nhau $M_1, M_2, M_3, M_4$, nhưng ô của $M_4$ bị ghi nhầm số liệu:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $M_1$ & $M_2$ & $M_3$ & $M_4$ \\\\\n'
        '\\hline\n'
        'Tỉ lệ & $%d\\%%$ & $%d\\%%$ & $%d\\%%$ & $%d\\%%$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao bảng số liệu trên không hợp lí và tìm tỉ lệ phần trăm đúng cho nhóm $M_4$.\n'
        '\\item Tính số lượng phần tử thực tế thuộc mỗi nhóm $M_1, M_2, M_3, M_4$.\n'
        '\\end{enumEX}'
    ) % (n_tot, p1, p2, p3, p4_bad)
    c1 = n_tot * p1 // 100
    c2 = n_tot * p2 // 100
    c3 = n_tot * p3 // 100
    c4 = n_tot * p4_true // 100
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng bốn tỉ lệ ghi trong bảng là: $%d\\%% + %d\\%% + %d\\%% + %d\\%% = %d\\%% \\neq 100\\%%$, nên bảng số liệu chưa hợp lí.\\\\\n'
        'Tỉ lệ phần trăm đúng của nhóm $M_4$ là: $100\\%% - (%d\\%% + %d\\%% + %d\\%%) = %d\\%%$.\n'
        '\\item Số lượng phần tử của từng nhóm:\\\\\n'
        '- Nhóm $M_1$: $\\dfrac{%d}{100} \\cdot %d = %d$ (phần tử);\\\\\n'
        '- Nhóm $M_2$: $\\dfrac{%d}{100} \\cdot %d = %d$ (phần tử);\\\\\n'
        '- Nhóm $M_3$: $\\dfrac{%d}{100} \\cdot %d = %d$ (phần tử);\\\\\n'
        '- Nhóm $M_4$: $\\dfrac{%d}{100} \\cdot %d = %d$ (phần tử).\n'
        '\\end{enumEX}'
    ) % (p1, p2, p3, p4_bad, p1 + p2 + p3 + p4_bad, p1, p2, p3, p4_true, p1, n_tot, c1, p2, n_tot, c2, p3, n_tot, c3, p4_true, n_tot, c4)
    return _p4_wrap(noidungcauhoi, loigiai)
